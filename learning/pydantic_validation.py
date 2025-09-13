from pydantic import BaseModel, EmailStr, ValidationError

# class User(BaseModel):
#     id: int
#     name: str
#     is_active: bool = True
#     email: EmailStr | None = None

# # validate / parse incoming dict (coercion happens by default)
# data = {"id": "1", "name": "Ahmed", "email": "ahmed@example.com"}
# user = User.model_validate(data)        # use model_validate in v2
# print(user)                            # User(id=1, name='Ahmed', is_active=True, email='ahmed@example.com')

# # serialize back to dict / JSON
# print(user.model_dump())               # dict
# print(user.model_dump_json())          # JSON string

# from pydantic import Field
# from datetime import datetime

# class Event2(BaseModel):
#     id: int
#     created_at: datetime = datetime.now()   # BAD: same timestamp reused!

# class Event(BaseModel):
#     id: int
    # created_at: datetime = Field(default_factory=datetime.now)


# #generate a print statement for this to explain

# event1 = Event2(id=1)
# event2 = Event(id=2)
# event3 = Event2(id=3)
# event4 = Event(id=4)

# print(event1)
# print(event2)
 
# print(event3)
# print(event4)
 
# from pydantic import BaseModel
# from typing import Optional

# class User(BaseModel):
#     id: int
#     nickname: str | None = None
#     email: Optional[str] = None

# # Example usage
# data = {"id": 101, "nickname": "Coder123", "email": ';'}
# user = User(**data)

# # Print the user instance
# print(user)  # User(id=101, nickname='Coder123', email='coder123@example.com')
# from pydantic import BaseModel, field_validator

# class Product(BaseModel):
#     price: float

#     # Validator in "before" mode: runs on raw input before parsing
#     @field_validator("price", mode="before")
#     def parse_price(cls, v):
#         if isinstance(v, str) and v.endswith("$"):
#             v = v[:-1]  # Remove currency symbol
#         return v

#     # Validator in "after" mode: runs on parsed/converted value
#     @field_validator("price", mode="after")
#     def validate_price(cls, v):
#         if v < 0:
#             raise ValueError("Price must be a positive value")
#         return v

# # Example usage
# product1 = Product(price="100$")
# print(product1)  # Product(price=100.0)

# product2 = Product(price=50)
# print(product2)  # Product(price=50.0)

# # This will raise a ValueError because the price is negative
# # product3 = Product(price=-10)


from pydantic import BaseModel
from typing import Generic, TypeVar, List, Dict

T = TypeVar("T")

class Response(BaseModel, Generic[T]):
    data: T
    success: bool

# Example 1: Integer data
res_int = Response[str](data="123", success=True)
print(res_int)  # Response(data=123, success=True)

# Example 2: String data
res_str = Response[str](data="Operation completed", success=True)
print(res_str)  # Response(data='Operation completed', success=True)

# Example 3: List of integers
res_list = Response[List[int]](data=[1, 2, 3, 4], success=True)
print(res_list)  # Response(data=[1, 2, 3, 4], success=True)

# Example 4: Dictionary data
res_dict = Response[Dict[str, str]](data={"key": "value"}, success=False)
print(res_dict)  # Response(data={'key': 'value'}, success=False)

# Example 5: Nested Response
nested_res = Response[Response[int]](data=Response[int](data=42, success=True), success=True)
print(nested_res)
# Response(data=Response(data=42, success=True), success=True)