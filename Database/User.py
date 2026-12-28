
from Database.Base import add_row,get_row,set_attribute,change_attribute
t = "Player_info"


def add_player(db,uid):
    add_row(db,"Player_Info","Id",uid)

def get_player(db,uid):
    var = get_row(db,"Player_Info","Id",uid)
    return var

def increase_cells(db,uid, a):
    change_attribute(db,t,"Cells",a,uid)

def increase_level(db,uid, a):
    change_attribute(db,t,"Level",a,uid)

def increase_capacity(db,uid,a):
    change_attribute(db,t,"Capacity",a,uid)

def save_rolls(db,uid,a,rtime):
    set_attribute(db,t,"Rolls",a,uid)
    set_attribute(db,t,"Roll_Refill",rtime,uid)


def save_claims(db,uid,a,ctime):
    set_attribute(db,t,"Claims",a,uid)
    set_attribute(db,t,"Claim_Refill",ctime,uid)

def save_streak(db,uid,a):
    set_attribute(db,t,"Bad_Streak",a,uid)

def save_kills(db,uid,a,ktime):
    set_attribute(db,t,"Kill_count",a,uid)
    set_attribute(db,t,"Kill_Refill",ktime,uid)

def save_Upgrade(db,uid,cell_cost):
    increase_level(db,uid,1)
    increase_cells(db,uid,-cell_cost) #name misleading lol
    increase_capacity(db,uid,1)


def consume_claim(db,uid,now):
    pass