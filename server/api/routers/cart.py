from datetime import datetime, timezone

from bson import ObjectId
from bson.errors import InvalidId
from fastapi import APIRouter, Depends, Header, HTTPException
from pymongo import ReturnDocument
from pymongo.asynchronous.database import AsyncDatabase

from api.db import get_db
from api.schemas import CartItemIn, CartItemOut, CartItemPatch, CartOut

router = APIRouter(prefix="/cart", tags=["cart"])


def get_user_id(x_user_id: str = Header()) -> str:
    return x_user_id


def parse_item_id(item_id: str) -> ObjectId:
    try:
        return ObjectId(item_id)
    except InvalidId:
        raise HTTPException(status_code=422, detail="Invalid itemId")


def serialize(cart: dict | None) -> CartOut:
    items = [
        CartItemOut(
            item_id=str(i["_id"]),
            product_id=i["product_id"],
            quantity=i["quantity"],
        )
        for i in (cart["items"] if cart else [])
    ]
    return CartOut(items=items, total_quantity=sum(i.quantity for i in items))


@router.get("", response_model=CartOut)
async def get_cart(
    user_id: str = Depends(get_user_id),
    db: AsyncDatabase = Depends(get_db),
):
    return serialize(await db.carts.find_one({"user_id": user_id}))


@router.post("/items", response_model=CartOut, status_code=201)
async def add_item(
    body: CartItemIn,
    user_id: str = Depends(get_user_id),
    db: AsyncDatabase = Depends(get_db),
):
    now = datetime.now(timezone.utc)
    cart = await db.carts.find_one_and_update(
        {"user_id": user_id, "items.product_id": body.product_id},
        {"$inc": {"items.$.quantity": body.quantity}, "$set": {"updated_at": now}},
        return_document=ReturnDocument.AFTER,
    )
    if cart is None:
        cart = await db.carts.find_one_and_update(
            {"user_id": user_id},
            {
                "$push": {
                    "items": {
                        "_id": ObjectId(),
                        "product_id": body.product_id,
                        "quantity": body.quantity,
                    }
                },
                "$set": {"updated_at": now},
                "$setOnInsert": {"created_at": now},
            },
            upsert=True,
            return_document=ReturnDocument.AFTER,
        )
    return serialize(cart)


@router.patch("/items/{item_id}", response_model=CartOut)
async def update_item(
    item_id: str,
    body: CartItemPatch,
    user_id: str = Depends(get_user_id),
    db: AsyncDatabase = Depends(get_db),
):
    cart = await db.carts.find_one_and_update(
        {"user_id": user_id, "items._id": parse_item_id(item_id)},
        {
            "$set": {
                "items.$.quantity": body.quantity,
                "updated_at": datetime.now(timezone.utc),
            }
        },
        return_document=ReturnDocument.AFTER,
    )
    if cart is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return serialize(cart)


@router.delete("/items/{item_id}", status_code=204)
async def delete_item(
    item_id: str,
    user_id: str = Depends(get_user_id),
    db: AsyncDatabase = Depends(get_db),
):
    oid = parse_item_id(item_id)
    cart = await db.carts.find_one_and_update(
        {"user_id": user_id, "items._id": oid},
        {
            "$pull": {"items": {"_id": oid}},
            "$set": {"updated_at": datetime.now(timezone.utc)},
        },
    )
    if cart is None:
        raise HTTPException(status_code=404, detail="Item not found")
