create or replace function s_sql_dds.fn_etl_data_load(start_date date, end_date date)
returns void as $$
begin
    -- Очищаем целевую таблицу перед вставкой (опционально, для тестов)
    truncate table s_sql_dds.t_sql_source_structured;

    insert into s_sql_dds.t_sql_source_structured (
        id, client_name, category, price, quantity, status, event_date, valid_from, valid_to, is_active
    )
    select 
        cast(id as int),
        coalesce(nullif(client_name, ''), 'unknown'), -- Заменяем пустые имена
        lower(category),                             -- Приводим категорию к нижнему регистру
        cast(nullif(price, 'ERROR') as numeric),     -- Игнорируем ошибки в цене
        abs(cast(quantity as int)),                  -- Убираем минус у количества
        upper(status),
        cast(event_date as date),
        cast(valid_from as timestamp),
        cast(valid_to as timestamp),
        case when is_active in ('1', 'true', 'yes') then true else false end
    from s_sql_dds.t_sql_source_unstructured
    -- Фильтр по периоду, который передается из Python
    where cast(event_date as date) between start_date and end_date;
end;
$$ language plpgsql;