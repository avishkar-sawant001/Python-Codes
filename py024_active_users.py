users = [
    {"name": "Avishkar", "active": True},
    {"name": "Om", "active": False},
    {"name": "Rahul", "active": True},
    {"name": "Priya", "active": False}
]

def get_active_users(users):
    return [user["name"] for user in users if user["active"] == True]

print(get_active_users(users))
okk
