from sqlalchemy import Column, String, Integer, Text
from pydantic import BaseModel
from src.config.db import Base

class DocumentModel(Base):
    __tablename__='documents'
    id=Column(Integer, primary_key=True)
    title=Column(String(255))
    original_text=Column(Text)
    summary=Column(Text)

class DocumentSchema(BaseModel):
    title: str
    original_text:str

class DocumentOutSchema(BaseModel):
    id: int
    title: str
    original_text:str
    summary:str