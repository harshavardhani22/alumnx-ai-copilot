import re
from sqlalchemy.orm import Session
from ..models import KnowledgeChunk

def chunk_text(content: str, title: str):
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", content) if p.strip()]
    chunks=[]; current=""
    for paragraph in paragraphs:
        if len(current)+len(paragraph) > 1100 and current:
            chunks.append(current); current=paragraph
        else: current=(current+"\n\n"+paragraph).strip()
    if current: chunks.append(current)
    return [{"title":title,"text":c} for c in chunks]

def ingest(db: Session, content: str, title: str):
    chunks=chunk_text(content,title)
    db.add_all([KnowledgeChunk(title=x["title"],content=x["text"]) for x in chunks])
    db.commit()
    return len(chunks)

def retrieve(db: Session, query: str, limit: int=4):
    terms=set(re.findall(r"[a-z0-9]{3,}", query.lower()))
    ranked=[]
    for row in db.query(KnowledgeChunk).all():
        words=set(re.findall(r"[a-z0-9]{3,}", row.content.lower()))
        score=len(terms & words)/max(1,len(terms))
        if score: ranked.append((score,{"title":row.title,"text":row.content}))
    ranked.sort(key=lambda x:x[0],reverse=True)
    return [{**item,"score":round(score,3)} for score,item in ranked[:limit]]

def load_seed(db: Session):
    from pathlib import Path
    if db.query(KnowledgeChunk).count()==0:
        path=Path(__file__).resolve().parents[2]/"data"/"knowledge_base.txt"
        if path.exists(): ingest(db,path.read_text(encoding="utf-8"),"Alumnx setup notice")
