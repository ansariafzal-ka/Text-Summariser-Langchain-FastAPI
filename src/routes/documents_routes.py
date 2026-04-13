from fastapi import APIRouter, Depends, status
from src.config.db import get_db
from src.models.documents_models import DocumentSchema, DocumentOutSchema
from src.controllers import documents_controllers
from typing import List

router = APIRouter(prefix='/api/v1/document', tags=['documents'])

@router.get('/summaries', response_model=List[DocumentOutSchema], status_code=status.HTTP_200_OK)
def get_summarise(db=Depends(get_db)):
    return documents_controllers.get_summaries(db)

@router.get('/summaries/{summary_id}',response_model=DocumentOutSchema, status_code=status.HTTP_200_OK)
def get_summary(summary_id:int, db=Depends(get_db)):
    return documents_controllers.get_summary(summary_id, db)

@router.post('/summarise',response_model=DocumentOutSchema, status_code=status.HTTP_201_CREATED)
def create_summary(request:DocumentSchema, db=Depends(get_db)):
    return documents_controllers.create_summary(request, db)

@router.delete('/delete/{summary_id}',response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_summary(summary_id:int, db=Depends(get_db)):
    return documents_controllers.delete_summary(summary_id, db)