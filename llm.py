import os
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import Optional

class EmailClassification(BaseModel):
    category: str = Field(description="MUST be one of: spam, no_reply_needed, decision_needed, no_decision_needed, auto_reply")
    reason: str = Field(description="Reason for classification")
    reply_subject: Optional[str] = Field(default=None)
    reply_body: Optional[str] = Field(default=None)
    schedule_title: Optional[str] = Field(default=None)
    schedule_time: Optional[str] = Field(default=None)

def get_llm_chain(provider: str):
    fallback_llm = ChatOllama(model="deepseek-r1:8b", temperature=0, format="json")
    
    if provider == "openai" and os.getenv("OPENAI_API_KEY"):
        primary_llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"), model="gpt-4o-mini", temperature=0)
        primary_chain = primary_llm.with_structured_output(EmailClassification)
        return primary_chain.with_fallbacks([fallback_llm]), "OpenAI"
    
    return fallback_llm, "Ollama (Fallback)"