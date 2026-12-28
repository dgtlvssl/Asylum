

t = "Whishlist"

def add_whishlist(db,uid,cid):
    db.execute(f"INSERT OR IGNORE INTO {t} (User_Id,Char_Id) VALUES(?,?)", (uid,cid))



def remove_wishlist(db,uid,cid):
    db.execute(f"DELETE FROM {t} WHERE Owner_Id = ? AND Char_Id = ?", (uid,cid))

def get_wishlist(db,uid):
    return db.execute(""" 
    SELECT c.*
    FROM Wishlist as w
    JOIN Characters AS c ON c.Id = w.Char_Id
    WHERE w.User_Id = ?
    """, (uid,)).fetchall()