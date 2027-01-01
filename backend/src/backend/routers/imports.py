from datetime import datetime
from pathlib import Path
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from backend.db import get_session
from backend.models import Import
from backend.storage import LocalStorage, get_storage

router = APIRouter(prefix="/api/imports", tags=["imports"])

ALLOWED_SUFFIXES = {".csv", ".xlsx"}
MAX_UPLOAD_BYTES = 20 * 1024 * 1024

SessionDep = Annotated[Session, Depends(get_session)]
StorageDep = Annotated[LocalStorage, Depends(get_storage)]


class ImportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    original_filename: str
    status: str
    row_count: int | None
    created_at: datetime


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ImportOut)
def create_import(file: UploadFile, session: SessionDep, storage: StorageDep) -> Import:
    filename = file.filename or ""
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST, "Only .csv and .xlsx files are supported"
        )
    if file.size is not None and file.size > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status.HTTP_413_CONTENT_TOO_LARGE, "File is larger than 20 MB"
        )

    file_key = storage.save(file.file, suffix)
    record = Import(original_filename=filename, file_key=file_key)
    session.add(record)
    session.commit()
    session.refresh(record)
    return record


@router.get("/{import_id}", response_model=ImportOut)
def get_import(import_id: UUID, session: SessionDep) -> Import:
    record = session.get(Import, import_id)
    if record is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Import not found")
    return record
