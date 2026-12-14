from pathlib import Path
from flask_migrate import init, upgrade
from sqlalchemy import inspect
from app import db, app

MIGRATIONS = Path(__file__).resolve().with_name('migrations')
def table_exists(model):
    return inspect(db.engine).has_table(model.__tablename__)


def prepare_migrations(model):
    directory = str(MIGRATIONS)
    if not (MIGRATIONS / 'env.py').exists():
        init(directory=directory)
    version = MIGRATIONS / "versions"
    version.mkdir(exist_ok=True)
    if any(version.glob("*.py")):
        upgrade(directory=directory)


    def include_object(obj, name, type_, reflected, compare):
        return type_ != "table" or name in (model.__tablename__, "post")
    app.extensions['migrate'].configure_args["include_object"] = include_object
    return directory