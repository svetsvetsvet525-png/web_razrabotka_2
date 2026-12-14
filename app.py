from flask import Flask
from flask import render_template, flash, redirect, request, url_for
from flask_login import LoginManager, current_user, login_user, logout_user
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import FlaskForm
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash
from extensions import db
from forms import Login, RegistrationForm
from models import User

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login_manager = LoginManager(app)
@login_manager.user_loader
def load_user(user_id): 
    try:
        return db.session.get(User, int(user_id)) 
    except (TypeError, ValueError): 
        return None

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.strip().lower(),
            password_hash=generate_password_hash(form.password.data),
        )
        db.session.add(user)
        try:
            db.session.commit() 
        except IntegrityError:
            db.session.rollback()
            flash('Имя пользователя или почта уже заняты.')
        else:
            flash('Регистрация завершена. Теперь войдите.')
            return redirect(url_for('login'))
    return render_template('register.html', title='Регистрация', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = Login()
    if form.validate_on_submit():
        flash('получен логин пользователя {}, запомнить {}'.format(form.name_user.data, form.remember.data))
        return redirect('/index')
    return render_template('login.html', title='Вход', form=form)

@app.route('/user/<username>')
def user_profile(username):
    return render_template('hello.html', name=username)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name', '')
    return f'Hello {name}'

@app.route('/index')
def index(r):
    user = {'username':''}
    post = [{'autor': {'username': 'Тим Кук'}, 'body': 'a'},
                {'autor': {'username': 'Илон Макс'}, 'body': 'b'}]
    return render_template('index.html', title='Home', user=user, posts=post)



if __name__ == '__main__':
    app.run(debug=True)