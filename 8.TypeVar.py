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

T = TypeVar("T",bound=str)

def longest(items:list[T]) -> T:
    return max(items, key=len)

class Named:
    name:str

def get_name(name:Named):
    return f"{name} is name."


# TypeVar with constrains - it restricts what it takes for argument

U = TypeVar('T', str,int)

def add(a:T,b:T) -> T:  # it either accpets str+str or int+int not str+int
    return a+b

print(add(4,5))
print(add("hello","world"))
print(add('u',4))




