
from Database.Base import get_row,set_attribute,get_attribute


def add_character(db,uid,user,name,avatar):
    db.execute("""
    INSERT INTO Characters (Id, Username, Display, Url) VALUES(?,?,?,?)
    ON CONFLICT(Id) DO UPDATE SET
    Username = excluded.Username,
    Display = excluded.Display,
    Url = excluded.Url
    """, (uid,user,name,avatar))
    
def get_all_characters(db):
    c = db.cursor()
    c.execute("SELECT * FROM Characters")
    return [dict(char) for char in c.fetchall()]



def get_character(db,uid):
    return get_row(db,"Characters","Id",uid)

def get_traits(db,uid,name):
    a = db.execute(f"SELECT Trait FROM Traits WHERE Type = ? AND Char_Id = ?", (name,uid)).fetchall()
    return [b["Trait"] for b in a]

def update_character(db,uid,name,val):
    set_attribute(db,"Characters",name,val,uid,"Id")
