# Generic lets you write any type while preserving the type safety. Like list[int] is a list of int. and so for the string

from typing import TypeVar

# T = TypeVar("int")

def show_email(user_id:T) -> T:
    return f'{user_id} is user_id'

print(show_email(30))
print(show_email("hello"))


# using TypeVar in generic form


# T = TypeVar("T")

# TypeVar with bounds

# T = TypeVar("T",bound=str)

def longest(items:list[T]) -> T:
    return max(items, key=len)

class Named:
    name:str

def get_name(name:Named):
    return f"{name} is name."


# TypeVar with constrains - it restricts what it takes for argument

U = TypeVar('T', str,int)

# def add(a:T,b:T) -> T:  # it either accpets str+str or int+int not str+int
#     return a+b

# print(add(4,5))
# print(add("hello","world"))
# print(add('u',4)) # Error because it is str+int


# Repositary

from typing import TypeVar,Generic,Protocol
T = TypeVar("T")

class Repositary(Generic[T]):
    def __init__(self, model_class: type[T]) -> None:
        self.model_class = model_class
        self.data :dict[int,T]= {}

    def get(self,id:int) -> T|None:
        return self.data.get(id)

    def save_to(self,id:int, entity:T) -> None:
        self.data[id] = entity



class User:
    def __init__(self, name:str) -> None:
        self.name = name
class Post:
    def __init__(self, title:str) -> T:
        self.title= title

user_info: Repositary[User]=Repositary(User)
user_info.save_to(2,User('Ujjwal'))
print(type(user_info.get(2)))


