import re
from pathlib import Path
SKILLS=["python","java","sql","javascript","typescript","react","node.js","fastapi","spring boot","docker","kubernetes","aws","azure","gcp","postgresql","mysql","mongodb","pandas","numpy","machine learning","llm","rag","langchain","langgraph","git","rest api","html","css","communication","excel","power bi"]
def extract_text(filename: str, data: bytes):
    ext=Path(filename).suffix.lower()
    if ext==".pdf":
        import fitz
        doc=fitz.open(stream=data,filetype="pdf")
        return "\n".join(page.get_text() for page in doc)
    if ext==".docx":
        from docx import Document
        import io
        doc=Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Only PDF and DOCX files are supported")
def analyse(text: str):
    lower=text.lower()
    skills=[s for s in SKILLS if s in lower]
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    return {"skills":skills,"summary":" ".join(lines[:5])[:700],"text_length":len(text)}
