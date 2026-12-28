


from Reference.balance import Rarity_base as Rarity
t = "Inventory"
def inventory_add_character(db,uid,cid):
    db.execute(f"INSERT INTO {t} (Owner_Id,Char_Id) VALUES(?,?)", (uid,cid))


def inventory_remove_character(db,uid,cid):
    db.execute(f"DELETE FROM {t} WHERE Owner_Id = ? AND Char_Id = ?", (uid,cid))

def get_inventory(db,uid):
    return db.execute(""" 
    SELECT c.*, i.Nickname, i.Claim_date
    FROM Inventory as i
    JOIN Characters AS c ON c.Id = i.Char_Id
    WHERE i.Owner_Id = ?
    ORDER by i.Claim_date
    """, (uid,)).fetchall()
def get_item(db,uid,cid):
    return db.execute(f"SELECT 1 FROM {t} WHERE Owner_Id = ? AND Char_Id = ?", (uid,cid)).fetchone()

def count_slots(db,uid):
    count = db.execute("""
    SELECT c.Rarity
    FROM Inventory as i
    join Characters as c
    on c.Id = i.Char_Id
    WHERE i.Owner_Id = ?
    """, (uid,)).fetchall()
    slots = sum(Rarity[char[0]].slot_cost for char in count)
    return slots
def count_owners(db,cid):
    return db.execute("""
    SELECT COUNT(*) FROM Inventory WHERE Char_Id = ?
    """, (cid,)).fetchone()[0]

def nickname_character(db,uid,cuid,nick):
    db.execute("UPDATE Inventory SET Nickname = ? WHERE Owner_Id = ? AND Char_Id = ?", (nick,uid,cuid))

def change_owner(db,new_uid,old_uid,cuid):
    db.execute("UPDATE Inventory SET Owner_Id = ? WHERE Owner_Id = ? AND Char_Id = ?", (new_uid,old_uid,cuid))