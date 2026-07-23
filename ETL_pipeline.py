import ast
from datetime import datetime
import os
import pandas as pd
import requests

# Example: Fetch data from a sample API
# url = "https://api-web.nhle.com/v1/standings-season"
def fetch_api_data(url):
    response = requests.get(url)
    return pd.DataFrame(response.json())

# Convert JSON response to Python objects
# file_path = r"C:\Users\VenuGopal\Desktop\Data Engineering Learning Modules\Practice\Project_1.csv"
# df = pd.read_csv("Project_1.csv")
# df.to_csv("Project_1.csv",mode="a", index=False, header= not os.path.exists(file_path))

def normalize_date(df):
    # # Step 2: Convert JSON-like strings into dicts
    # df["seasons"] = df["seasons"].apply(ast.literal_eval)
    # Step 3: Normalize JSON into columns
    # df_final = pd.json_normalize()

    # Step 4: Combine with currentDate
    # df_final = pd.concat([df[["currentDate"]], df_normalized], axis=1)

    # Step 5: Add run timestamp
    df["run_timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Step 6: Drop duplicates (based on season id)
    # df.drop_duplicates(subset=["id"], inplace=True)

    return df

def save_data(df_final,file_path):
     # Step 7: Append clean rows to file (with header only once)
    # file_path = r"C:\Users\VenuGopal\Desktop\Data Engineering Learning Modules\Practice\Project_1_clean.xlsx"
    df_final.to_csv(file_path, index=False, mode= 'a', header=not os.path.exists(file_path))
    df_final.to_excel("Data-Engineering-Projects\Files\Demo1.xlsx",index=False)