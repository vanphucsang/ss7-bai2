from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

STATUS_PENDING = "PENDING"
STATUS_SHIPPING = "SHIPPING"
STATUS_DELIVERED = "DELIVERED"

VALID_STATUSES = [STATUS_PENDING, STATUS_SHIPPING, STATUS_DELIVERED]

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": STATUS_PENDING},
    {"id": 2, "customer_name": "Tran Thi B", "status": STATUS_SHIPPING}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found!")
        
    if data.status not in VALID_STATUSES:
        raise HTTPException(status_code=422, detail="Trạng thái không hợp lệ")
        
    order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}