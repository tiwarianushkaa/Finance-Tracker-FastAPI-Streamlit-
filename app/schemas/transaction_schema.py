from pydantic import BaseModel

class TransactionCreate(BaseModel):
    amount: float
    type: str
    category: str
    user_id: int


class TransactionResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    user_id: int

    class Config:
        from_attributes = True