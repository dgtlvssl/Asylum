from Reference.balance import Rarity_base as rarities
from configuration import kill_bonus_val, kill_bonus_max_days

def kill_value(rarity,claim_date,now):
    days = (now - claim_date).days
    days = min(max(days,0), kill_bonus_max_days)
    v = rarities[rarity].value
    return round(v *(1 + 1*kill_bonus_val * days))