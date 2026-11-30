# it restricts the value of a variable to a specific set of options
from pydantic import BaseModel
from typing import Literal

def get_status(status: Literal['active','inactive','pending']) -> None:
    return f'Status is {status}'
print(get_status('active'))  # Valid
print(get_status('inactive'))# Valid  
print(get_status('offline')) # Invalid, will raise a type checker error like mypy, but will run without error at runtime



# llm roles - killer use case of literal

class LLMMsg(BaseModel):
    role: Literal['system', 'user', 'assistant']
    content: str    

# validcases
system_user= LLMMsg(role='system', content='This is a system message') 
user_msg= LLMMsg(role='user', content='This is a user message')

# badcases
system_user= LLMMsg(role='assistant', content='This is a system message')  # Invalid, will raise a validation error

print(system_user)

