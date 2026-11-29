#seven basic types you usually use:

'''
price:float=19.5
name:str= 'Binod'
is_published:bool=True
num:int=5
bytes:bytes=b'hello'
nothing:None=None

'''


# this expects a dict
def get_email(user:dict) -> str:
    return user['name']


# when the user_id is not found, then it return {} and this is key error to the get_email function
def fetch_user(user_id:int) -> dict:

    return {
        1: {'name': 'Alice'},
        2: {'name': 'Bob'}
    }.get(user_id, {})

print(get_email(fetch_user(1)))  # Alice
print(get_email(fetch_user(3)))  # KeyError: 'name'