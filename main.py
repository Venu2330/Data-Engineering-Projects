from ETL_pipeline import fetch_api_data,normalize_date,save_data

url = "https://api-web.nhle.com/v1/standings-season"
file_path = r"C:\Users\VenuGopal\Desktop\Data Engineering Learning Modules\Practice\Project-1\Files\Project_1_clean.csv"

df = fetch_api_data(url)
df_final =  normalize_date(df)
save_data(df_final,file_path)
print("Successfully completed")