from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..dependencies import get_db

router = APIRouter()


@router.post("/{order_id}/items/", response_model=schemas.OrderItem)
def add_product_to_order(
    order_id: int,
    item: schemas.OrderItemCreate,
    db: Session = Depends(get_db),
):
    """Добавить товар в заказ
    - Если товар уже есть в заказе: увеличить количество
    - Если товара нет в наличии: вернуть ошибку
    """
    try:
        result = crud.add_product_to_order(db, order_id, item)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
