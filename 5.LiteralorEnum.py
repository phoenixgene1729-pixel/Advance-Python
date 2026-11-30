#  Literal and Enum are used to define a set of constant values in Python. 
# Literal is used to specify a specific value, while Enum is used to create a set of named values.


#  use of Literal in Pydantic model to define a field that can only take specific string values.
from pydantic import BaseModel
from enum import Enum
from typing import Literal

class Sentiment(BaseModel):
    sentiment : Literal['positive', 'negative', 'neutral']
    confidence :float


msg= Sentiment(sentiment='positive', confidence=0.95)
print(msg.sentiment)


#  Enum is used to create a set of named values that can be used as constants in your code. you can use it into another field 
# if you want to restrict the values of that field to the values defined in the Enum.


class EnumSentiment(Enum):
    POSITIVE = 'positive'
    NEGATIVE = 'negative'
    NEUTRAL = 'neutral'

messg= Sentiment(sentiment=EnumSentiment.POSITIVE.value, confidence=0.95)
print(messg.sentiment)



