from typing import Literal
class AssistantMsg:
    # role = Literal('Assistant')
    content : str|None
    tool_calls : list[str]| None


def extract_msg(msg:AssistantMsg) -> str:
    if msg.content is not None:
        print(msg.content)
    if msg.tool_calls is  None:
        return ""
    return "\n".join(f'Tool call: {tool}' for tool in msg.tool_calls)

model=AssistantMsg()
model.content = 'Ujjwal'
model.tool_calls= ['Tool1', 'Tool2', 'Tool3']
print(extract_msg(model))
    