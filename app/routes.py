from fastapi import APIRouter, HTTPException
from typing import List
from bson import ObjectId
from datetime import datetime


from .database import get_collection
from .models import ItemCreate, ItemUpdate, ItemOut


router = APIRouter(prefix="/items", tags=["items"])




def serialize(doc: dict) -> dict:
if not doc:
return doc
return {
"id": str(doc.get("_id")),
"name": doc.get("name"),
"description": doc.get("description"),
"price": doc.get("price"),
"quantity": doc.get("quantity"),
"created_at": doc.get("created_at"),
}




@router.post("/", response_model=ItemOut)
def create_item(item: ItemCreate):
col = get_collection()
doc = item.dict()
doc["created_at"] = datetime.utcnow()
res = col.insert_one(doc)
created = col.find_one({"_id": res.inserted_id})
return serialize(created)




@router.get("/", response_model=List[ItemOut])
def list_items():
col = get_collection()
docs = list(col.find().sort("created_at", -1))
return [serialize(d) for d in docs]




@router.get("/{item_id}", response_model=ItemOut)
def get_item(item_id: str):
col = get_collection()
if not ObjectId.is_valid(item_id):
raise HTTPException(status_code=400, detail="Invalid id")
doc = col.find_one({"_id": ObjectId(item_id)})
if not doc:
raise HTTPException(status_code=404, detail="Item not found")
return serialize(doc)




@router.put("/{item_id}", response_model=ItemOut)
def update_item(item_id: str, item: ItemUpdate):
col = get_collection()
if not ObjectId.is_valid(item_id):
raise HTTPException(status_code=400, detail="Invalid id")
update_data = {k: v for k, v in item.dict().items() if v is not None}
if not update_data:
raise HTTPException(status_code=400, detail="No fields to update")
res = col.find_one_and_update(
{"_id": ObjectId(item_id)},
{"$set": update_data},
return_document=True,
)
if not res:
raise HTTPException(status_code=404, detail="Item not found")
return serialize(res)




@router.delete("/{item_id}")
def delete_item(item_id: str):
col = get_collection()
if not ObjectId.is_valid(item_id):
raise HTTPException(status_code=400, detail="Invalid id")
res = col.delete_one({"_id": ObjectId(item_id)})
if res.deleted_count == 0:
raise HTTPException(status_code=404, detail="Item not found")
return {"deleted": True}