from sqlalchemy import inspect

from sqlalchemy import URL, create_engine


url = URL.create(
    "mysql+pymysql",
    host="relational.fel.cvut.cz",
    port=3306,
    username="guest",
    password="ctu-relational",
    database="financial",
)

engine = create_engine(url)


inspector = inspect(engine)
tables = inspector.get_table_names()

print(tables)