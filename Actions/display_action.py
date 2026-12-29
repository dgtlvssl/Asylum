
from Database.Base import db_action
from Database.Character import get_character as get_char
from Database.Character import get_traits
def get_character(cid):
    with db_action() as db:
        char = get_char(db,cid)
        return char

def get_character_traits(cid):
    with db_action() as db:
        origins = get_traits(db,cid,"Origin")
        classes = get_traits(db,cid,"Class")
        if not origins:
            origins = ["None"]
        if not classes:
            classes = ["None"]
        traits = dict(Origin=origins,Class=classes)
        return traits
    