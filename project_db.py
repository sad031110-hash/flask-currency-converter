from sqlalchemy import String, Float, create_engine, URL
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

# 1. Твої дані
PGUSER = "postgres"
PGPASSWORD = "BezmanK01"  # Впиши пароль тут
PGHOST = "localhost"
PGPORT = "5432" # Перевір, 5432 чи 5433
DB_NAME = "web_convertor"

# 2. Створюємо URL об'єкт (це вирішує проблеми з кодуванням пароля)
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=PGUSER,
    password=PGPASSWORD,
    host=PGHOST,
    port=PGPORT,
    database=DB_NAME,
)

# 3. Створюємо engine з примусовим клієнтським кодуванням UTF8
engine = create_engine(
    connection_url, 
    client_encoding='utf8',
    echo=True # Це покаже в терміналі всі SQL команди, що зручно для навчання
)

Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Conversion(Base):
    __tablename__ = 'conversions'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    from_currency: Mapped[str] = mapped_column(String(3))
    to_currency: Mapped[str] = mapped_column(String(3))
    amount: Mapped[float] = mapped_column(Float)
    result: Mapped[float] = mapped_column(Float)

def init_db():
    print("Спроба створити таблиці...")
    Base.metadata.create_all(engine)
    print("Таблиці успішно створені!")

if __name__ == "__main__":
    init_db()