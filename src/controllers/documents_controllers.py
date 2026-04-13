from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from src.models.documents_models import DocumentModel, DocumentSchema
from src.helpers.ai_model import generate_summary

def get_summaries(db:Session):
    try:
        documents = db.query(DocumentModel).all()
        return documents
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f'Failed to get the documents: {e}')
    
def get_summary(summary_id:int, db:Session):
    try:
        document = db.query(DocumentModel).get(summary_id)
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Document not found with id :{summary_id}')
        return document
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f'Failed to get the document with id {summary_id}: {e}')
    
def create_summary(request:DocumentSchema, db:Session):
    try:
        ai_summary = generate_summary(text=request.original_text)
        new_document = DocumentModel(
            title=request.title,
            original_text=request.original_text,
            summary=ai_summary
        )
        db.add(new_document)
        db.commit()
        db.refresh(new_document)

        return new_document
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f'Failed to create the summary: {e}')
    
def delete_summary(summary_id:int, db:Session):
    try:
        document = db.query(DocumentModel).get(summary_id)
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Document not found with id :{summary_id}')
        db.delete(document)
        db.commit()
        return None
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f'Failed to delete the summary: {e}')
    
