create table s_sql_dds.t_dm_task (
    id int,
    client_name text,
    category_id int,      -- ID из справочника
    status_id int,        -- ID из справочника
    price numeric,
    quantity int,
    event_date date,
    valid_from timestamp,
    is_active boolean
);