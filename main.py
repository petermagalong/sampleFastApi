from fastapi import FastAPI
from app.middleware.timing import timing_middleware
from app.routes.issues import router as issues_router

app = FastAPI()

app.middleware("http")(timing_middleware)

app.include_router(issues_router)

# items = [{"id": 1, "name": "item1"}, {"id": 2, "name": "item2"}, {"id": 3, "name": "item3"}]

# @app.get("/health")
# def health_check():
#     return {"status": "okay"}


# @app.get("/items")
# def read_items():
#     return items

# @app.get("/items/{item_id}")
# def read_item(item_id: int):
#     print(items)
#     for item in items:
#         print(item["id"])
#         if item["id"] == item_id:
#             return item
#     return {"error": "Item not found"}

# @app.post("/items")
# def create_item(item: dict):
#     items.append(item)
#     return item