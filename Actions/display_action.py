
from Database.Base import db_action
from Database.Character import get_character as get_char

def get_character(cid):
    with db_action() as db:
        char = get_char(db,cid)
        return char