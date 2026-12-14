from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired
from wtforms.validators import DataRequired, Email, EqualTo, Length

class Login(FlaskForm):
    name_user = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')

class RegistrationForm(FlaskForm):
    username = StringField(
        'Имя пользователя',
        validators=[DataRequired(), Length(max=64)]
    )
    email = StringField(
        'Электронная почта',
        validators=[DataRequired(), Email(), Length(max=120)]
    )
    password = PasswordField(
        'Пароль',
        validators=[DataRequired(), Length(min=8, max=128)]
    )
    confirm = PasswordField(
        'Повторите пароль',
        validators=[
            DataRequired(),
            EqualTo('password', message='Пароли должны совпадать.')
        ]
    )
    submit = SubmitField('Зарегистрироваться')