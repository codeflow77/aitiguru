from fastapi import APIRouter, Depends, Form, HTTPException

from api_service.dependencies import get_orders_repository
from api_service.repositories import OrdersRepository
from api_service.exc import NotEnoughGoodsInStock


orders_router = APIRouter()


@orders_router.post("/goods")
async def add_goods_to_order(
    order_id: int = Form(..., gt=0),
    goods_id: int = Form(..., gt=0),
    amount: int = Form(..., gt=0),
    orders_repository: OrdersRepository = Depends(get_orders_repository),
):
    try:
        result = await orders_repository.add_goods_to_order(
            order_id=order_id,
            goods_id=goods_id,
            amount=amount,
        )
    except NotEnoughGoodsInStock:
        raise HTTPException(
            status_code=409,
            detail="Not enough goods in stock",
        )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Order or goods not found",
        )

    return {
        "order_id": result.order_id,
        "goods_id": result.goods_id,
        "amount": result.amount,
    }

