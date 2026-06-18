from datetime import datetime
from bson import ObjectId

def serialize_value(value):
    if isinstance(value, ObjectId):
        return str(value)
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, list):
        return [serialize_value(item) for item in value]
    if isinstance(value, dict):
        return {key: serialize_value(item) for key, item in value.items()}
    return value

def serialize_doc(doc):
    if doc is None:
        return None
    item = dict(doc)
    if "_id" in item:
        item["_id"] = str(item["_id"])
        item.setdefault("id", item["_id"])
    return serialize_value(item)
