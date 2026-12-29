from sqlalchemy import func
from ..models import Message, Conversation, Feedback, Sentiment

def dashboard(db):
    conversations=db.query(func.count(Conversation.id)).scalar() or 0
    messages=db.query(func.count(Message.id)).scalar() or 0
    tokens=db.query(func.coalesce(func.sum(Message.input_tokens+Message.output_tokens),0)).scalar() or 0
    cost=db.query(func.coalesce(func.sum(Message.estimated_cost),0.0)).scalar() or 0.0
    fb=db.query(Feedback.rating,func.count(Feedback.id)).group_by(Feedback.rating).all()
    sentiments=db.query(Sentiment.label,Sentiment.source,func.count(Sentiment.id)).group_by(Sentiment.label,Sentiment.source).all()
    categories=db.query(Message.category,func.count(Message.id)).filter(Message.role=="user").group_by(Message.category).all()
    return {"conversations":conversations,"messages":messages,"total_tokens":tokens,"estimated_cost":round(cost,8),"feedback":[{"label":x,"count":n} for x,n in fb],"sentiment":[{"label":x,"source":s,"count":n} for x,s,n in sentiments],"question_categories":[{"label":x,"count":n} for x,n in categories]}
