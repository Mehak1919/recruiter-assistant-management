from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from usecase.user_usecase import (
    signup_user,
    login_user,
    add_user,
    get_all_users,
    update_user_data,
    delete_user_data
)

user_bp = Blueprint("user_bp", __name__)

@user_bp.route("/signup", methods=["POST"])
def signup():

    data = request.get_json()

    result = signup_user(data)

    return jsonify({
        "message": "User created successfully"
    })

@user_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    result = login_user(data)

    return jsonify(result)

@user_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():

    return jsonify({
        "message": "Logout successful"
    })

# CREATE
@user_bp.route("/users", methods=["POST"])
def create():

    data = request.json

    name = data.get("name")
    email = data.get("email")

    user = add_user(name, email)

    return jsonify({
        "message": "User created",
        "name": user.name,
        "email": user.email
    })


# READ
@user_bp.route("/users", methods=["GET"])
def get_users():

    users = get_all_users()

    result = []

    for user in users:
        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

    return jsonify(result)


# UPDATE
@user_bp.route("/users/<int:user_id>", methods=["PUT"])
def update(user_id):

    data = request.json

    name = data.get("name")
    email = data.get("email")

    user = update_user_data(user_id, name, email)

    if not user:
        return jsonify({"message": "User not found"})

    return jsonify({"message": "User updated"})


# DELETE
@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
def delete(user_id):

    result = delete_user_data(user_id)

    if not result:
        return jsonify({"message": "User not found"})

    return jsonify({"message": "User deleted"})