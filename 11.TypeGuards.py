# You can create custom user narrowing
from typing import TypeVar, TypeGuard
T = TypeVar('T')

def str_list(data: list[object]) -> TypeGuard(list[str]):
    # return True if all data is string
    return all(isinstance(x,str) for x in data)

def process(items:list[object]) -> str:
    if str_list(items):
        return "\n".join(items)
    else:
        return "not all strings"
    

print(process(['ujjwal','Binod']))
print(process(['Raj',32]))
