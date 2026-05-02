create or replace function s_sql_dds.fn_dm_data_load(start_dt date, end_dt date)
returns void as $$
begin
    -- 1. Наполняем справочники уникальными значениями из структурированной таблицы
    insert into s_sql_dds.t_dim_category (name)
    select distinct category from s_sql_dds.t_sql_source_structured
    on conflict (name) do nothing;

    insert into s_sql_dds.t_dim_status (name)
    select distinct status from s_sql_dds.t_sql_source_structured
    on conflict (name) do nothing;

    -- 2. Очищаем витрину и загружаем данные с джойнами на справочники
    truncate table s_sql_dds.t_dm_task;

    insert into s_sql_dds.t_dm_task
    select 
        src.id,
        src.client_name,
        cat.id as category_id,
        st.id as status_id,
        src.price,
        src.quantity,
        src.event_date,
        src.valid_from,
        src.is_active
    from s_sql_dds.t_sql_source_structured src
    left join s_sql_dds.t_dim_category cat on src.category = cat.name
    left join s_sql_dds.t_dim_status st on src.status = st.name
    where src.event_date between start_dt and end_dt;
end;
$$ language plpgsql;