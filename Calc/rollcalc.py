import random
from Reference.balance import Rarity_base as rarities


def refill_per_hour(rem, last, maxi, now):
    if last is None or last is None or now // 3600 > last // 3600:
        rem = maxi
    return rem, now



def pick_random():
    n = list(rarities.keys())
    vs = [v.chance for v in rarities.values()]
    r = random.choices(n,weights=vs,k=1)
    return r[0]



def choose_random(c):
    return random.choice(c)