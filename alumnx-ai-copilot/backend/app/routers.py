import uuid, re
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import desc
from .db import get_db
from .models import Conversation, Message, Feedback, Sentiment, ResumeAnalysis
from .schemas import ChatRequest, FeedbackRequest, KnowledgeIngestRequest
from .services.knowledge import retrieve, ingest
from .services.ai import generate
from .services.resume import extract_text, analyse
from .services.mcp_jobs import search_jobs
from .services.analytics import dashboard

router=APIRouter()

def estimate_cost(inp,out):
    from .config import settings
    return (inp*settings.model_input_cost_per_million+out*settings.model_output_cost_per_million)/1_000_000

def classify(q):
    q=q.lower()
    if any(x in q for x in ["job","career","resume","role","vacancy"]): return "career_and_jobs"
    if any(x in q for x in ["course","program","cohort","founder","alumnx"]): return "program_information"
    if any(x in q for x in ["price","cost","token","usage"]): return "usage_and_cost"
    return "general_question"

def sentiment_of(text):
    pos={"thanks","great","good","helpful","love","awesome","excellent"}; neg={"bad","angry","frustrated","useless","hate","disappointed","terrible"}
    words=set(re.findall(r"[a-z]+",text.lower()))
    p=len(words&pos); n=len(words&neg)
    return ("positive" if p>n else "negative" if n>p else "neutral", min(.95,.55+.1*abs(p-n)))

@router.get("/conversations")
def list_conversations(db:Session=Depends(get_db)):
    rows=db.query(Conversation).order_by(desc(Conversation.updated_at)).limit(50).all()
    return [{"id":r.id,"title":r.title,"updated_at":r.updated_at.isoformat()} for r in rows]

@router.post("/chat")
def chat(req:ChatRequest,db:Session=Depends(get_db)):
    conv=db.get(Conversation,req.conversation_id) if req.conversation_id else None
    if not conv:
        conv=Conversation(id=str(uuid.uuid4()),title=req.message[:48])
        db.add(conv); db.flush()
    history=db.query(Message).filter_by(conversation_id=conv.id).order_by(Message.id.desc()).limit(8).all()
    db.add(Message(conversation_id=conv.id,role="user",content=req.message)); db.flush()
    category=classify(req.message); sources=[]; inp=out=0
    if category=="career_and_jobs" and ("find" in req.message.lower() or "job" in req.message.lower()):
        answer="I can help you find opportunities. Upload your resume using the paperclip button, or tell me a role keyword such as AI Engineer or Backend Developer."
    else:
        chunks=retrieve(db,req.message)
        if chunks:
            context="\n\n".join(f"[{i+1}] {c['text']}" for i,c in enumerate(chunks))
            prompt=f"Answer only using the context below. If the answer is not supported, clearly say it is not in the provided Alumnx knowledge base. Cite sources as [1], [2].\nCONTEXT:\n{context}\nQUESTION: {req.message}"
            answer,inp,out=generate(prompt)
            if not answer: answer="Based on the available Alumnx knowledge base: "+chunks[0]["text"][:1000]+"\n\nPlease configure GEMINI_API_KEY for a conversational generated answer."
            sources=[{"title":c["title"],"excerpt":c["text"][:220],"score":c["score"]} for c in chunks]
        else:
            answer="I couldn't find enough supporting information in the currently loaded Alumnx Knowledge Base to answer that reliably. Please add the official Knowledge Base content in the Knowledge Base section, or ask a question about information already provided."
    cost=estimate_cost(inp,out)
    msg=Message(conversation_id=conv.id,role="assistant",content=answer,sources=sources,input_tokens=inp,output_tokens=out,estimated_cost=cost,category=category)
    db.add(msg)
    label,confidence=sentiment_of(req.message)
    db.add(Sentiment(conversation_id=conv.id,label=label,confidence=confidence,source="ai_evaluated"))
    conv.updated_at=datetime.now(timezone.utc); db.commit(); db.refresh(msg)
    return {"conversation_id":conv.id,"message_id":msg.id,"answer":answer,"sources":sources,"category":category,"usage":{"input_tokens":inp,"output_tokens":out,"estimated_cost":cost}}

@router.get("/conversations/{conversation_id}")
def get_conversation(conversation_id:str,db:Session=Depends(get_db)):
    conv=db.get(Conversation,conversation_id)
    if not conv: raise HTTPException(404,"Conversation not found")
    return {"id":conv.id,"title":conv.title,"messages":[{"id":m.id,"role":m.role,"content":m.content,"sources":m.sources,"usage":{"input_tokens":m.input_tokens,"output_tokens":m.output_tokens,"estimated_cost":m.estimated_cost},"category":m.category,"created_at":m.created_at.isoformat()} for m in db.query(Message).filter_by(conversation_id=conversation_id).order_by(Message.id).all()]}

@router.post("/feedback")
def feedback(req:FeedbackRequest,db:Session=Depends(get_db)):
    db.add(Feedback(conversation_id=req.conversation_id,message_id=req.message_id,rating=req.rating,comment=req.comment,source="human_provided")); db.commit(); return {"status":"saved"}

@router.post("/resume/analyse")
async def resume(file:UploadFile=File(...),db:Session=Depends(get_db)):
    data=await file.read()
    if len(data)>8*1024*1024: raise HTTPException(413,"File exceeds 8 MB limit")
    try: text=extract_text(file.filename or "resume.pdf",data)
    except Exception as e: raise HTTPException(400,str(e))
    result=analyse(text)
    row=ResumeAnalysis(filename=file.filename or "resume",extracted_skills=result["skills"],summary=result["summary"]); db.add(row); db.commit(); db.refresh(row)
    return {"id":row.id,"filename":row.filename,**result}

@router.post("/jobs/search")
async def jobs(query:str="",resume_text:str=""):
    return await search_jobs(query,resume_text)

@router.get("/analytics")
def analytics(db:Session=Depends(get_db)): return dashboard(db)

@router.post("/knowledge/ingest")
def knowledge(req:KnowledgeIngestRequest):
    count=ingest(db,req.text,req.title)
    return {"status":"ingested","chunks_loaded":count}

@router.get("/health")
def health():
    from .config import settings
    return {"status":"ok","gemini_configured":bool(settings.gemini_api_key),"mcp_configured":bool(settings.alumnx_mcp_url)}
