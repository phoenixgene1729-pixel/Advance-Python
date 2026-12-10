# Protocols in python is a way of duck typing with type safety. Instead of requiring a class to inherit from a
# base class, a Protocol defines a set of methods and attributes. Any class that has those methods and
# attributes is considered to implement the Protocol — automatically, without inheritance.

from typing import Protocol
class Serialize(Protocol):
    def to_dict(self) -> dict[str,object]:
        pass


class User:
    def __init__(self,name,address):
        self.name=name
        self.address = address

    def to_dict(self) -> dict[str,object]:
        return {'name': self.name,'address':self.address}

#  Here it does not need an inheritance which is done by the protocols
def save_to_json(obj:Serialize,path:str) -> None:
    import json
    with open(path, 'w') as f:
        json.dump(obj.to_dict(),f)


save_to_json(User('Ujjwal',"birtamode"), 'user.json')

