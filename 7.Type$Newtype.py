# Type is alias to give a name to the type. For example, when you write a function house(name:str, student: list[dict[str,int]|None])
# the create the chaos. so type let you give the name for an individual which makes the function more readable.
from typing import NewType

type UserId = str
type Userage= int
type UserCollection = list[dict[str,int]]


# def student(user_id:UserId,clothes: UserCollection) -> int:



# What newtype does it , it create the distinct type to the typechecker but not for the runtime. for example, if user_id and post_id is both integer
# typechecker calls it a day
def checker(user_id:UserId) -> int:
    return f"User id is {user_id}"

User_id= NewType("UserId",int)
Post_id = NewType("Post_id", int)

user_id = User_id(123)
post_d = Post_id(345)

print(checker(user_id))
print(checker(post_d)) #type checker would caught it on runtime



