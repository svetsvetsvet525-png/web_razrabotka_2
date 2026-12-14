from flask_migrate import migrate, upgrade
from app import app
from migrate import prepare_migrations,table_exists
from models import User

if __name__ == '__main__':
    with app.app_context():
        folder = prepare_migrations(User)
        if not table_exists(User):
            migrate(directory=folder, message='user_table')
        upgrade(directory=folder)
        print('таблица готова')