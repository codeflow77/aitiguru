poetry run python -m api_service.create_db_tables && \
poetry run python -m api_service.exec_sql_script insert_categories.sql && \
poetry run python -m api_service.exec_sql_script test_data_fill_in.sql