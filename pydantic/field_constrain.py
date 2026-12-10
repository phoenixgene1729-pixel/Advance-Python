# fields lets you include the constrains, descriptions,default and examples that pydantic has to validate

from pydantic import BaseModel,StringConstraints, Field
from typing import Annotated

#  number constrains

class stats(BaseModel):
    temp :int = Field(ge=0,le=1000)
    top_p :int= Field(gt=0,lt=10)
    batch_size : int= Field(ge=1000, le=100)


# sample1= stats(temp=-1, top_p= 5, batch_size=424)
# print(sample1)


#  string constrains

class User(BaseModel):
    name:str= Field(min_length=5)
    address:str= Field(max_length=50)
    password: str = Annotated[str, StringConstraints(min_length=5,max_length=20)]

usr1= User(name='ujjwal',address='biratmode',password='abcedefd')
print(usr1)