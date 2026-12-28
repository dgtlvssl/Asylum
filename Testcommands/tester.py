from collections import Counter
from Calc.rollcalc import pick_random
from Reference.balance import Rarity_base as Rarity

for n,r in Rarity.items():
    print(n,r.chance)

print(Counter(pick_random() for i in range(150)))