from passlib.context import CryptContext
import hashlib

helper_for_pass = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

class User:
    def __init__(self, name: str, password: str, email: str, age: int):
        self.name = name
        self.password = password
        self.email = email
        self.age = age


    def to_dict(self):
        return {
            "name": self.name,
            "password": self.password,
            "email": self.email,
            "age": self.age
        }
    @staticmethod
    def from_dict(data: dict):
        return User(
            name=data.get("name"),
            password=data.get("password"),
            email=data.get("email"),
            age=data.get("age")
        )

    @staticmethod
    def has_user_password(password: str) -> str:
        return helper_for_pass.hash(password)