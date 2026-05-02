from src.get_dataset import get_dataset
from src.load_data_to_db import load_data_to_db
from src.fill_structured_table import fill_structured_table
from src.fill_dm_table import fill_dm_table
import pandas as pd
from sqlalchemy import create_engine
from src.config import PG_URI, MYSQL_URI



def etl():
    s_date = "2020-01-01"
    e_date = "2030-12-31"

    data = get_dataset()
    load_data_to_db(data, PG_URI)
    fill_structured_table(PG_URI, s_date, e_date)
    fill_dm_table(PG_URI, s_date, e_date)
    fill_mysql_from_v_dm_task(PG_URI, MYSQL_URI)


def fill_mysql_from_v_dm_task(pg_uri, mysql_uri):
    # 1. Создаем движки (engines) для обеих баз
    pg_engine = create_engine(pg_uri)
    mysql_engine = create_engine(mysql_uri)

    # 2. Читаем данные из витрины (VIEW) Postgres в таблицу Pandas (DataFrame)
    # Здесь мы просто делаем SELECT из вашего уже готового представления
    df = pd.read_sql("SELECT * FROM s_sql_dds.v_dm_task", pg_engine)

    if df.empty:
        print("⚠️ Витрина в Postgres пуста. Нечего переносить.")
        return

    # 3. Записываем данные в MySQL
    # if_exists='replace' — удалит старую таблицу и создаст новую с данными
    # index=False — не будет создавать лишнюю колонку с индексами строк
    df.to_sql('t_dm_task_mysql', con=mysql_engine, if_exists='replace', index=False)