from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]
AllowedStatus = Literal["PENDING", "SHIPPING", "DELIVERED"]

class StatusUpdate(BaseModel):
    status: AllowedStatus

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Order not found!"
        )
    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Order not found!"
        )
        
    order["status"] = data.status

    return {
        "status": "success", 
        "message": "Cập nhật trạng thái thành công", 
        "data": order
    }