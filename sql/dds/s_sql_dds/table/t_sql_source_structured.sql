create table s_sql_dds.t_sql_source_structured (
    id int,
    client_name text,
    category text,
    price numeric,
    quantity int,
    status text,
    event_date date,
    valid_from timestamp,
    valid_to timestamp,
    is_active boolean
);