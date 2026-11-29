def get_coordinates( coordinates: tuple[str, ...]):
    for coordinate in coordinates:
        print(coordinate)

get_coordinates(('ram','ani','mass'))



# bad practice when assinging the empty to a list rather than using None.

def get_item(item:str, items:list[str]=[]):
    items.append(item)
    return items

get_item("apple")  # This will create a new list and append "apple"
get_item("banana")  # This will append "banana" to the same list created in the previous call


# good practice is to use None as the default value and create a new list inside the function if needed.

def get_item_good(item:str, items:list[str]=None):
    if items is None:
        items = []
    items.append(item)
    return items

get_item_good("apple")  # This will create a new list and append "apple"
get_item_good("banana")  # This will create a new list and append "banana"


# Optional and Union types

def get_user_info(user_id:int) -> dict[str, str] | None:
    return {
        1: {'name': 'Alice', 'email': 'alice@example.com'}}.get(user_id, None)
print(get_user_info(1) )
print(get_user_info(2) )  # Returns None since user_id 2 is not found