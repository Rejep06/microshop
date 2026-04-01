from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.v1.products.schemas import (
    ProductCreate,
    ProductUpdate,
    ProductUpdatePartial,
)
from core.models import Product


async def get_products(session: AsyncSession) -> list[Product]:
    q = select(Product).order_by(Product.id)
    result = await session.execute(q)
    return list(result.scalars().all())


async def get_product(session: AsyncSession, product_id: int) -> Product | None:
    return await session.get(Product, product_id)


async def create_product(session: AsyncSession, product_in: ProductCreate) -> Product:
    product = Product(**product_in.model_dump())
    session.add(product)
    await session.commit()
    return product


async def update_product(
    session: AsyncSession,
    product: Product,
    product_in: ProductUpdate | ProductUpdatePartial,
    partial: bool = False,
) -> Product:
    for key, value in product_in.model_dump(exclude_unset=partial).items():
        setattr(product, key, value)

    await session.commit()
    return product


async def delete_product(session: AsyncSession, product: Product) -> None:
    await session.delete(product)
    await session.commit()
