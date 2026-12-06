from pydantic import BaseModel, Field


class CartItemIn(BaseModel):
    product_id: str
    quantity: int = Field(ge=1, le=99)


class CartItemPatch(BaseModel):
    quantity: int = Field(ge=1, le=99)


class CartItemOut(BaseModel):
    item_id: str
    product_id: str
    quantity: int


class CartOut(BaseModel):
    items: list[CartItemOut]
    total_quantity: int
