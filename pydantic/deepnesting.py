from pydantic import BaseModel, Field
from typing import Literal

class ToolCallFunction(BaseModel):
    name:str
    argument: str

class ToolCall(BaseModel):
    id:str
    type: Literal['function'] = 'function'
    function : ToolCallFunction  

class Message(BaseModel):
    role: Literal['system','user','assistant','tool']
    content: str|None = None
    tool_calls:list[ToolCall]|None=None
    tool_call_id : str|None = None

class ChatRequest(BaseModel):
    model:str
    messages: list[Message]
    tools:list[dict]|None = None
    temperature : float = Field(default=0.7, ge=0.0, le=2.0)
    max_token:int= Field(default=1024,ge=1)


req=ChatRequest(
    model = 'GPT-Astra 6.3',
    messages = [{'role':'assistant',
                'content':None,
                'tool_calls':[{'id':'call123',
                               'type':'function',
                               'function':{'name':'get_weather',
                                           'argument':'{"location":"kathmandu"}'}}

    ]}]
)

print(req.messages[0].tool_calls[0].function.name)