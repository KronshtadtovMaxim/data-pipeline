import psycopg2

def fill_structured_table(conn_str, start_dt, end_dt):
    with psycopg2.connect(conn_str) as conn:
        with conn.cursor() as cur:
            cur.execute("select s_sql_dds.fn_etl_data_load(%s, %s)", (start_dt, end_dt))
        conn.commit()