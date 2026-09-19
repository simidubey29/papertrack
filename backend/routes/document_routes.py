from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from database import get_db
from db_models import DocumentTable
from models import DocumentCreate, DocumentResponse
from auth import get_current_user

router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])

@router.get("", response_model=List[DocumentResponse])
async def get_documents(current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(DocumentTable).where(DocumentTable.user_id == current_user["id"]))
    return result.scalars().all()

@router.post("", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def create_document(doc: DocumentCreate, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    new_doc = DocumentTable(**doc.model_dump(), user_id=current_user["id"])
    db.add(new_doc)
    await db.commit()
    await db.refresh(new_doc)
    return new_doc

@router.delete("/{doc_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(doc_id: str, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(DocumentTable).where(DocumentTable.id == doc_id, DocumentTable.user_id == current_user["id"])
    )
    doc = result.scalars().first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found or unauthorized")

    await db.delete(doc)
    await db.commit()
    return None