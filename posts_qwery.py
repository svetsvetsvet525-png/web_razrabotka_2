from app import app, db
from models import User, Post
if __name__ == '__main__':
    with app.app_context():
        dima = db.session.scalar(db.select(User).where(User.username == 'Dima'))
        rita = db.session.scalar(db.select(User).where(User.username == 'Rita'))

        if dima is None:
            print('пользователь не найден')

        body = 'я сегодня...'
        post = db.session.scalar(dima.posts.select().where(Post.body == body))
        if post is None:
            post = Post(body=body,author=dima)
            db.session.add(post)
            db.session.commit()

        for author in (dima, rita):
            post = db.session.scalar(author.posts.select().order_by(Post.id))
            print(author.username, post)