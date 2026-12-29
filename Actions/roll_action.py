from error import GameError
from Database.Base import db_action
from Database.User import add_player, get_player, save_rolls
from Database.Character import get_all_characters
from Calc.rollcalc import pick_random,choose_random,refill_per_hour
import time





def roll(uid):
    with db_action() as db:
        add_player(db,uid)
        player = get_player(db,uid)
        now = int(time.time())
        rolls_left, last_refill = refill_per_hour(player["Rolls"], player["Roll_Refill"],player["Max_Rolls"],now)
        if rolls_left <= 0:
            m,s = divmod(3600-(now % 3600),60)
            raise GameError(f"No rolls left! (Reset happens in **{m} minutes** and **{s} seconds!**)")
        
        characters = get_all_characters(db)
        if not characters:
            raise GameError("Couldnt access database!")
        rand_type = pick_random()
        c = [char for char in characters if char["Rarity"] == rand_type]
        if not c:
            c = [char for char in characters if char["Rarity"] == "Npc"]
        choice = choose_random(c)
        rolls_left -= 1
        save_rolls(db,uid, rolls_left,last_refill)
        return choice

def get_rolls(uid):
    with db_action() as db:
        user = get_player(db,uid)
        return user["Rolls"],user["Max_Rolls"]
        
