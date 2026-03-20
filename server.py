from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

users_db = {}
next_id = 1


class UserCreate(BaseModel):
    name: str           
    email: str          
    age: Optional[int] = None  

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

@app.get("/")
def home():
    return {"message": "API is running!"}

@app.get("/users")
def list_users():
    return {"users": list(users_db.values()), "total": len(users_db)}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.post("/users", status_code=201)
def create_user(user: UserCreate):
    global next_id
    new_user = {"id": next_id, "name": user.name,
                "email": user.email, "age": user.age}
    users_db[next_id] = new_user
    next_id += 1
    return new_user

@app.patch("/users/{user_id}")
def update_user(user_id: int, updates: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = {k: v for k, v in updates.model_dump().items() if v is not None}
    users_db[user_id].update(update_data)
    return users_db[user_id]

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    deleted = users_db.pop(user_id)
    return {"message": "Deleted", "user": deleted}