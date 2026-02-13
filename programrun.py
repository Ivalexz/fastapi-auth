from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from user import User
from user import helper_for_pass
import json

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/register")
def register(name: str, password: str, email: str, age: int):

    if not name or not password or not email or not age:
        return {"msg": "All fields are required"}

    ha_passwork = User.has_user_password(password)
    user = User(name, ha_passwork, email, age)

    with open("users.txt", "a") as file:
        file.write(json.dumps(user.to_dict()) + "\n") #dumps-перетворює словник на json

    return {
        "msg": "User has been registered",
        "user": user.to_dict()
    }


@app.post("/login")
def login(name: str, password: str):
    with open("users.txt", "r") as file:
        for line in file:
            user_data = json.loads(line.strip()) #рядок JSON на словник
            user = User.from_dict(user_data)

            if user.name == name and helper_for_pass.verify(password, user.password):
                return {
                    "msg": "Login successful, OK",
                    "user": user.to_dict()
                }

    return {"msg": "Invalid credentials"}
