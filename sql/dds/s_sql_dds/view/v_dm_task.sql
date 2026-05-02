create or replace view s_sql_dds.v_dm_task as
select 
    id, 
    client_name, 
    category_id, 
    status_id, 
    price, 
    quantity, 
    event_date, 
    valid_from, 
    is_active
from s_sql_dds.t_dm_task;