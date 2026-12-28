import sqlite3
from contextlib import contextmanager

from configuration import base_db as b_db

@contextmanager
def db_action():
    ct = sqlite3.connect(b_db, timeout=5, isolation_level=None)
    ct.row_factory = sqlite3.Row
    try:

        ct.execute("PRAGMA foreign_keys = ON")
        ct.execute("BEGIN IMMEDIATE")
        yield ct
        ct.execute("COMMIT")
    finally:
        ct.close()


def create_table(table_name, columns):
    with db_action() as db:
        db.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({columns})")


def add_row(db,tab_n,val_n,val):
    db.execute(f"INSERT OR IGNORE INTO {tab_n} ({val_n}) VALUES(?)", (val,))

def get_row(db,tab_n, val_n, val, multiple=False):
    if multiple:
        return db.execute(f"SELECT * FROM {tab_n} WHERE {val_n}= ?", (val,)).fetchall()
    else:
        return db.execute(f"SELECT * FROM {tab_n} WHERE {val_n}= ?", (val,)).fetchone()
def set_attribute(db,tab_n,name,amount,uid,nid="Id"):
    db.execute(f"UPDATE {tab_n} SET {name} = ? WHERE {nid} = ?", (amount,uid))
    
def get_attribute(db,tab_n:str,name,idval,idn="Id"):
    a = db.execute(f"SELECT {name} FROM {tab_n} WHERE {idn} = ?", (idval,)).fetchone()
    if a is None:
        return None
    return a[0]

def change_attribute(db,tab_n,name,amount,uid,idn="Id"):
    var = get_attribute(db,tab_n,name,uid,idn)
    if var is None:
        var = 0
    var+= amount
    set_attribute(db,tab_n,name,var,uid,idn)