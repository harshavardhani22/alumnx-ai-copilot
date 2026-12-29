from pydantic import BaseModel, Field
from typing import Literal
class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    conversation_id: str | None = None
class FeedbackRequest(BaseModel):
    conversation_id: str
    message_id: int | None = None
    rating: Literal["happy", "neutral", "not_happy"]
    comment: str = ""
class KnowledgeIngestRequest(BaseModel):
    text: str = Field(min_length=20)
    title: str = "Knowledge Base"
