from app import app, db
from models import User

if __name__ == '__main__':
    with app.app_context():
        query = db.select(User).order_by(User.id)
        users = db.session.scalars(query).all()

        for user in users:
            print(user.id, user.username, user.email)
        if users:
            first_id = users[0].id
            print(db.session.get(User, first_id))