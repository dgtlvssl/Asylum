from dataclasses import dataclass


class Stats: #tba
    pass


@dataclass (frozen=True)
class Rarity:
    chance: float
    slot_cost: int
    count: int | None
    value : int 
    color: str
    icon: str
    low_tier: bool = True

Rarity_base = {
    "Pinnacle":    Rarity(0.04 ,5   ,1,    650, "#D41717",  "✨✨✨✨✨" ,low_tier=False),
    "Goated" :     Rarity(0.45 ,4   ,2,    200, "#FCDA45",  "🌟🌟🌟🌟"    ,low_tier=False),

    "Truecel" :    Rarity(1.26 ,3   ,3,    60,  "#870bc0",  "⭐⭐⭐"      ,low_tier=False),
    "Potential":   Rarity(4.5    ,2   ,4,    40,  "#66a5ee",  "⭐⭐"         ,low_tier=False),
    "Chud" :       Rarity(9.5   ,2    ,15,   12,  "#66ee73",  "⭐"),
    "Npc" :        Rarity(65   ,1   ,None, 6,   "#9B9A9A",  "⚪"),
    "Bum" :        Rarity(18   ,1   ,None, 4,   "#4D4D4D",  "🗑️"), 
    "Disposable" : Rarity(1    ,1   ,1, 2,      "#886F43",  "🚮"),

    "Unique" :     Rarity(0.25 ,4   ,1,    250, "#ff86d1",  "🎇"           ,low_tier=False), #will be outside pool
}