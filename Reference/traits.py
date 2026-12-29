from dataclasses import dataclass
from enum import Enum
class trait_type(Enum):
    Origin= "Origin"
    Class=  "Class"

@dataclass (frozen=True)
class trait:
    trait_type: trait_type
    name: str