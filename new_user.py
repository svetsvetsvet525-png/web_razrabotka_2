from app import app, db
from models import User

if __name__ == '__main__':
    with app.app_context():
        for name in ['Slava', 'Dima', 'Rita']:
            user = db.session.scalar(db.select(User).where(User.username == name))

            if user is None:
                user = User(username=name, email=f'{name}@example.com')
                db.session.add(user)
                db.session.commit()
            print(user.id, user.username,user.email)