from repository.user_repo import (
    create_user,
    get_users,
    get_user_by_id,
    get_user_by_email,
    update_user,
    delete_user
)
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from model.user_model import User

def signup_user(data):

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    hashed_password = generate_password_hash(password)

    return create_user(name, email, hashed_password)


def login_user(data):

    email = data.get("email")
    password = data.get("password")

    user = get_user_by_email(data["email"])

    if not user:
        return{"message": "User not found"}
    
    
    if check_password_hash(user.password, password):

        token = create_access_token(identity=user.email)

        return {
            "message": "Login successful",
            "token": token
        }

    return {"message": "Invalid password"}

def add_user(name, email):

    return create_user(name, email)


def get_all_users():

    return get_users()


def update_user_data(user_id, name, email):

    user = get_user_by_id(user_id)

    if not user:
        return None

    return update_user(user, name, email)


def delete_user_data(user_id):

    user = get_user_by_id(user_id)

    if not user:
        return False

    delete_user(user)

    return True