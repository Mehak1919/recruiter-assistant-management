from config.db import db
from model.user_model import User


def create_user(name, email, password):

    user = User(
        name=name,
        email=email,
        password=password
    )

    db.session.add(user)
    db.session.commit()

    return user

def get_user_by_email(email):
    return User.query.filter_by(email=email).first()

def get_users():

    users = User.query.all()

    return users


def get_user_by_id(user_id):

    return User.query.get(user_id)


def update_user(user, name, email):

    user.name = name
    user.email = email

    db.session.commit()

    return user


def delete_user(user):

    db.session.delete(user)
    db.session.commit()