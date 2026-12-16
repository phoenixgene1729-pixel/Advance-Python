# Why nesting is needed?
# because when llm does request , it contains messages and each messages has it own content and arguments, and tool calls.
# Here pydantic handles each data and validate it beautifully


from pydantic import BaseModel
from typing import Literal

# we create a class and validate its type

class Message(BaseModel):
    role:Literal['user','system','assistant']
    content:str

class ChatRequest(BaseModel):
    model:str
    messeges: list[Message]
    temperature : float = 0.7


req = ChatRequest(
    model='GPT 4.2',
    messeges=[{'role':'user','content':'This is a message from the user'}],
)

print(req.messeges[0].role)
