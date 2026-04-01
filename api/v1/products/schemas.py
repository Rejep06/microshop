from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    name: str
    description: str
    price: float


class ProductCreate(ProductBase):
    pass


class Product(ProductCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


class ProductUpdate(ProductCreate):
    pass


class ProductUpdatePartial(ProductUpdate):
    name: str | None = None
    description: str | None = None
    price: float | None = None


class ProductDelete(ProductCreate):
    pass
