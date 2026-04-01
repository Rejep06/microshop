from typing import Annotated

from fastapi import APIRouter, Path

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/")
async def list_items():
    return [
        "item1","item2",
    ]

items = [
    "item1",
    "item2",
]

@router.get("/{item_id}")
async def read_item(item_id: Annotated[int, Path(ge=1)]):
    return {"item": items[item_id]}