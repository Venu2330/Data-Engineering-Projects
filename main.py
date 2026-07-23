from ETL_pipeline import fetch_api_data,normalize_date,save_data
from Tables_Loading import Load_tables,Sql_Connection

# url = "https://api-web.nhle.com/v1/standings-season"
url="https://api.wazirx.com/sapi/v1/tickers/24hr"
# file_path = r"Data-Engineering-Projects\Files\Demo1.csv"

df = fetch_api_data(url)
df_final =  normalize_date(df)
# save_data(df_final,file_path)
engine = Sql_Connection()
print(engine)
Load_tables(df_final,engine)
print("Successfully completed")