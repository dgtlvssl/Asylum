


import time
from configuration import claim_regeneration,max_claims
from Calc.rollcalc import refill_per_hour
from Database.Base import db_action,get_attribute
from Database.User import add_player,save_claims,get_player
from Database.Character import get_character,add_character
from Database.Inventory import inventory_add_character,get_inventory,get_item,count_slots,count_owners
from error import GameError,ExtinctionError
from Reference.balance import Rarity_base as Rarity
def claim_character(uid,cid):
    with db_action() as db:
        add_player(db,uid)

        character = get_character(db,cid)
        if character is None:
            raise GameError(f"Character Not in data base!")
        inv_char = get_item(db,uid,cid)
        if inv_char:
            raise GameError(f"Character is already owned!")

        Capacity = get_attribute(db,"Player_Info","Capacity",uid)
        if not Capacity:
            Capacity = 8
    
        used_slots = count_slots(db,uid)
        c_cost = Rarity[character["Rarity"]].slot_cost
        if used_slots + c_cost > Capacity:
            raise GameError(f"**Inventory is full!**.\n{used_slots}/{Capacity}. Character requires **{c_cost}** available slots.")
        c_limit = Rarity[character["Rarity"]].count
        owners = count_owners(db,cid)
        if c_limit is not None and owners + 1 > c_limit:
            raise ExtinctionError(f"Character is extinct!!")
        now = int(time.time())
        player = get_player(db,uid)
        claims_left, last_refill = refill_per_hour(player["Claims"],player["Claim_Refill"],player["Max_Claims"],now)
        
        if claims_left <= 0:
            m,s = divmod(3600-(now % 3600),60)
            raise GameError(f"No claims left! (Reset happens in **{m} minutes** and **{s} seconds!**)")
        claims_left -=1
        save_claims(db,uid,claims_left,last_refill)
        inventory_add_character(db,uid,cid)
        return claims_left
