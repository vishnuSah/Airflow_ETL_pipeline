from sqlalchemy import create_engine 

def load_to_database(df):
    conn_string = "postgresql://airflow:airflow@postgres/airflow"

    engine = create_engine(conn_string)

    df.to_sql('countries', engine, if_exists='append', index=False)
    print("Data Inserted to table - countries")


    # sql = "select * from airflow.sample ; "

    # with engine.connect() as conn:
    #     result = conn.execute(sql)

    #     for row in result:
    #         print(row)

