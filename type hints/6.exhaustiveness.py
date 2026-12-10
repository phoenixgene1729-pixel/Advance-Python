


from typing_extensions import Literal,NoReturn


Role=Literal['system', 'user', 'assistant', 'function']

def assert_never(x:NoReturn) -> NoReturn:
    raise AssertionError(f"Unhandled type: {type(x).__name__}")


def llm_process(role: Role, content:str) -> str:
    if role == "system":
        return f'LLM system msg {content}'
    elif role == "user":
        return f'LLM user msg {content}'
    elif role == "assistant":
        return f'LLM assistant msg {content}'
    elif role == "function":
        return f' LLM function msg {content}'
    else:
        return assert_never(role)

print(llm_process(role='system',content='This is the content from the system engineer'))
