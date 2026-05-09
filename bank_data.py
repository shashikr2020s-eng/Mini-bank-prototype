# ===== ADMIN =====

admin = {
    "name": "shashi kumar",
    "account": "196",
    "Pin": 123456,
    "balance": 75000,
    "history": [],
    "blocked": False,
    "status": "Admin",
    "requests": []
}

# ===== USERS =====

user_1 = {
    "name": "Alex",
    "account": "166",
    "Pin": 654321,
    "balance": 95000,
    "history": [],
    "blocked": False,
    "status": "User"
}

user_2 = {
    "name": "Mario",
    "account": "2210",
    "Pin": 963258,
    "balance": 7000,
    "history": [],
    "blocked": False,
    "status": "User"
}

user_3 = {
    "name": "Michael",
    "account": "76",
    "Pin": 789654,
    "balance": 75800,
    "history": [],
    "blocked": False,
    "status": "User"
}

user_4 = {
    "name": "thala",
    "account": "205",
    "Pin": 777,
    "balance": 777777,
    "history": [],
    "blocked": False,
    "status": "User"
}

user_5 = {
    "name": "Lincon",
    "account": "194",
    "Pin": 6207,
    "balance": 777777,
    "history": [],
    "blocked": False,
    "status": "User"
}

user_6 = {
    "name": "Burrows",
    "account": "1911",
    "Pin": 88041,
    "balance": 774577,
    "history": [],
    "blocked": False,
    "status": "User"
}

# ===== USERNAME MAPPING =====

users = {

    "alex": user_1,
    "mario": user_2,
    "michael": user_3,
    "thala": user_4,
    "lincon": user_5,
    "burrows": user_6,

    "shashi kumar": admin
}

# ===== ACCOUNT NUMBER MAPPING =====

accounts = {

    "166": user_1,
    "2210": user_2,
    "76": user_3,
    "205": user_4,
    "194": user_5,
    "1911": user_6,

    "196": admin
}