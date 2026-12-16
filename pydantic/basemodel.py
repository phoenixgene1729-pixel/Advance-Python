# Type hints helps three people to read the code clearly( future You, HR and another developer) but it accepts the data as it. 
# Pydantic fills the gap by validating the data across the boundaries of the application

from pydantic import BaseModel

class User(BaseModel):
    name: str 
    email: str
    number : int

# user1= User(name='Ram',email='ram@gmail.com',number=980801232)
user1= User(name='Ram',email='ram@gmail.com') # it gives error because of no missing 'number'

print(user1)


