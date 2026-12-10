# type narrowing lets you choose specific type based on given options. It narrows down to specific type.

def is_None(data: int|None) -> str:
    if data is None:
        return 0
    else:
        return f'{data} is a number'


def type_narrow(data: int|str) -> str:
    if isinstance(data,int):
        # type checker narrows to int
        return f'Number is {data}'
    else:
        return f'Text is {data}'


# Trutiness narrowing

def exam(subject: list[str]|None) -> int:
    if subject:  # it's better to write 'not None' for better clarity.
        return len(subject)
    else:
        #narrowed down to None
        return None


    
