from APP.database import user_collection

def create_user(user_data):
    result = user_collection.insert_one(user_data)
    return str(result.inserted_id)

def get_users():
    users = []

    for user in user_collection.find():
        user["_id"] = str(user["_id"])
        users.append(user)

    return users