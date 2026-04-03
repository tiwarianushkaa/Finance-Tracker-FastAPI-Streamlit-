from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.transaction_model import Transaction


#  CREATE
def create_transaction(db: Session, data):
    txn = Transaction(
        amount=data.amount,
        type=data.type,
        category=data.category,
        user_id=data.user_id
    )
    db.add(txn)
    db.commit()
    db.refresh(txn)
    return txn


#  PAGINATION
def get_transactions_paginated(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(Transaction)
        .filter(Transaction.user_id == user_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


#  SORTING
def get_transactions_sorted(
    db: Session,
    user_id: int,
    sort_by: str = "id",
    order: str = "desc"
):
    query = db.query(Transaction).filter(Transaction.user_id == user_id)

    column = getattr(Transaction, sort_by, Transaction.id)

    if order == "desc":
        query = query.order_by(column.desc())
    else:
        query = query.order_by(column.asc())

    return query.all()


#  ANALYTICS (SUMMARY)
def get_transaction_summary(db: Session, user_id: int):
    total_income = db.query(func.sum(Transaction.amount)).filter(
        Transaction.user_id == user_id,
        Transaction.type == "income"
    ).scalar() or 0

    total_expense = db.query(func.sum(Transaction.amount)).filter(
        Transaction.user_id == user_id,
        Transaction.type == "expense"
    ).scalar() or 0

    balance = total_income - total_expense

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    }


#  DELETE (ADMIN)
def delete_transaction(db: Session, txn_id: int):
    txn = db.query(Transaction).filter(Transaction.id == txn_id).first()

    if not txn:
        return None

    db.delete(txn)
    db.commit()

    return txn