import psycopg2
import pandas as pd
from sqlalchemy import create_engine

def fill_dm_table(pg_conn_str, start_dt, end_dt):
    with psycopg2.connect(pg_conn_str) as conn:
        with conn.cursor() as cur:
            cur.execute("select s_sql_dds.fn_dm_data_load(%s, %s)", (start_dt, end_dt))
        conn.commit()

def transfer_to_mysql(pg_conn_str, mysql_conn_str):
    pg_engine = create_engine(pg_conn_str)
    df = pd.read_sql("select * from s_sql_dds.v_dm_task", pg_engine)
    mysql_engine = create_engine(mysql_conn_str)
    df.to_sql('t_dm_task', mysql_engine, if_exists='replace', index=False)