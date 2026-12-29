from Database.Base import create_table


def create_tables():
    create_table("Characters", """
    Id INTEGER PRIMARY KEY,
    Username TEXT NOT NULL,
    Display TEXT NOT NULL,
    Url TEXT NOT NULL,
    Rarity TEXT NOT NULL DEFAULT 'Unrated',
    
    Aggression INTEGER NOT NULL Default 0,
    Influence INTEGER NOT NULL Default 0,
    Charisma INTEGER NOT NULL Default 0,
    Kindness INTEGER NOT NULL Default 0,
    Intellect INTEGER NOT NULL Default 0,
    Shameless INTEGER NOT NULL Default 0,
    Bait INTEGER NOT NULL Default 0,
    Quirky INTEGER NOT NULL Default 0
    """)
    create_table("Traits", """ 
    Char_Id INTEGER NOT NULL,
    Type TEXT,
    Trait TEXT,
    PRIMARY KEY (Char_Id, trait),
    FOREIGN KEY (Char_Id) 
    REFERENCES Characters(Id)
    """)
    create_table("Player_Info", """
    Id INTEGER PRIMARY KEY,
    Level INTEGER NOT NULL DEFAULT 0,
    Cells INTEGER NOT NULL DEFAULT 0,
    Capacity INTEGER NOT NULL DEFAULT 0,
    Bad_Streak INTEGER NOT NULL DEFAULT 0,
    Kill_Count INTEGER NOT NULL DEFAULT 0,
    Kill_Refill TEXT,
    Rolls INTEGER NOT NULL DEFAULT 8,
    Max_Rolls INTEGER NOT NULL DEFAULT 8,
    Roll_Refill INTEGER,
    Claims INTEGER NOT NULL DEFAULT 4,
    Max_Claims INTEGER NOT NULL DEFAULT 4,
    Claim_Refill Integer
    """)
    create_table("Inventory", """ 
    Owner_Id INTEGER NOT NULL,
    Char_Id INTEGER NOT NULL,
    Nickname TEXT,
    Tier INTEGER NOT NULL DEFAULT 1,
    Claim_date TEXT DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (Owner_Id, Char_Id),
    FOREIGN KEY (Char_Id) 
    REFERENCES Characters(Id)
    """)
    create_table("Wishlist", """ 
    User_Id INTEGER NOT NULL,
    Char_Id INTEGER NOT NULL,
    
    PRIMARY KEY (User_Id, Char_Id),
    FOREIGN KEY (Char_Id) 
    REFERENCES Characters(Id)
    """)
