from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.schemas.transaction_schema import TransactionCreate, TransactionResponse
from app.services.transaction_service import (
    create_transaction,
    get_transactions_paginated,
    get_transactions_sorted,
    get_transaction_summary,
    delete_transaction
)
from app.core.dependencies import get_db, get_current_user
from app.core.rbac import require_role

router = APIRouter(prefix="/transactions", tags=["Transactions"])


#  CREATE
@router.post("/", response_model=TransactionResponse)
def add_transaction(
    data: TransactionCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    data.user_id = user["user_id"]
    return create_transaction(db, data)


#  PAGINATION
@router.get("/paginated", response_model=list[TransactionResponse])
def paginated_transactions(
    skip: int = Query(0),
    limit: int = Query(10),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return get_transactions_paginated(
        db=db,
        user_id=user["user_id"],
        skip=skip,
        limit=limit
    )


#  SORTING
@router.get("/sorted", response_model=list[TransactionResponse])
def sorted_transactions(
    sort_by: str = Query("amount"),
    order: str = Query("desc"),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return get_transactions_sorted(
        db=db,
        user_id=user["user_id"],
        sort_by=sort_by,
        order=order
    )


# ANALYTICS
@router.get("/summary")
def transaction_summary(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return get_transaction_summary(db, user["user_id"])


# 👑 DELETE (ADMIN)
@router.delete("/{txn_id}")
def remove_transaction(
    txn_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    txn = delete_transaction(db, txn_id)

    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return {"message": "Deleted successfully"}