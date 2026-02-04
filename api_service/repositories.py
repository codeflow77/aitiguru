from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from api_service.dbmodels import (
    GoodsModel,
    OrderModel,
    OrdersGoodsModel,
)
from api_service.exc import NotEnoughGoodsInStock


class OrdersRepository:

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]):
        self._session_factory = session_factory

    async def add_goods_to_order(
        self,
        order_id: int,
        goods_id: int,
        amount: int,
    ) -> OrdersGoodsModel | None:
        async with self._session_factory() as session:
            async with session.begin():
                order = await session.get(OrderModel, order_id)
                if not order:
                    return None

                goods = await session.get(GoodsModel, goods_id)
                if not goods:
                    return None

                # Проверка наличия товара
                if goods.stock_amount < amount:
                    raise NotEnoughGoodsInStock()

                # Проверяем, есть ли уже товар в заказе
                result = await session.execute(
                    select(OrdersGoodsModel).where(
                        OrdersGoodsModel.order_id == order_id,
                        OrdersGoodsModel.goods_id == goods_id,
                    )
                )
                order_goods = result.scalar_one_or_none()

                # Если товар уже есть — увеличиваем количество
                if order_goods:
                    order_goods.amount += amount
                else:
                    # Если товара нет — создаём новую запись
                    order_goods = OrdersGoodsModel(
                        order_id=order_id,
                        goods_id=goods_id,
                        amount=amount,
                    )
                    session.add(order_goods)

                # Уменьшаем остаток на складе
                goods.stock_amount -= amount

            return order_goods

