from sqlalchemy import URL, create_engine


url = URL.create(
    "postgresql+psycopg2",
    host="localhost",
    port=5433,
    username="postgres",
    password="Jersonelsa@15526",
    database="berka",
)

engine = create_engine(url)

