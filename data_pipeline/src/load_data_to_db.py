from sqlalchemy import create_engine

def load_data_to_db(df, conn_str): #загружаем всё как варчар в неструктурированную таблицу
    engine = create_engine(conn_str)
    df.astype(str).to_sql('t_sql_source_unstructured', engine, schema='s_sql_dds', if_exists='append', index=False)