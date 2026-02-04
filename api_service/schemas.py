from pydantic import BaseModel, Field


class AddGoodsToOrderSchema(BaseModel):
    goods_id: int = Field(..., gt=0)
    amount: int = Field(..., gt=0)

