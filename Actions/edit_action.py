
from Database.Base import db_action,set_attribute,add_row

from Database.Character import get_character

from error import GameError


def edit_character(cid, changes):
    with db_action() as db:
        for c,v in changes.items():
            set_attribute(db,"Characters",c,v,cid)
        char = get_character(db,cid)
        if char is None:
            raise GameError("Character doesnt exist!")
            
        return char

def give_trait(cid, n_trait,trait):
    with db_action() as db:
        db.execute(f"INSERT OR IGNORE INTO Traits (Char_Id,Type,Trait) VALUES(?,?,?)", (cid,n_trait,trait))
        char = get_character(db,cid)
        if char is None:
            raise GameError("Character doesnt exist!")
        

