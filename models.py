import sqlalchemy as sq
import sqlalchemy.orm as so
from flask_login import UserMixin
from extensions import db
from typing import Optional
from datetime import datetime, timezone
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


class User(UserMixin, db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sq.String(64), index=True, unique=True)
    email: so.Mapped[str] = so.mapped_column(sq.String(120), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sq.String(256))
    posts: so.WriteOnlyMapped['Post'] = so.relationship(back_populates='author')

    def __repr__(self):
        return '<User {}>'.format(self.username)

    def check_password(self, password):
        if not self.password_hash:
            return False
        else:
            check_password_hash(self.password_hash, password)

    def set_password_hash(self, password):
        self.password_hash = generate_password_hash(password)



    
    
class Post(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    body: so.Mapped[str] = so.mapped_column(sq.String(140))
    timestamp: so.Mapped[datetime] = so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))
    user_id: so.Mapped[int] = so.mapped_column(sq.ForeignKey(User.id), index=True)
    author: so.Mapped[User]  = so.relationship(back_populates='posts')

    def __repr__(self):
        return '<Post {}>'.format(self.body)