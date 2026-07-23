import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime


# 1. Connect to MySQL
def Sql_Connection():
    engine = create_engine("mysql+pymysql://root:root@localhost:3306/crypto_dw")
    return engine

# 2. Load Dimension Tables
def Load_tables(df_final,engine):
# dim_symbol
    dim_symbol = df_final[['symbol','baseAsset','quoteAsset']].drop_duplicates()
    dim_symbol['effective_date'] = datetime.now()
    dim_symbol['expiry_date'] = None
    dim_symbol['current_flag'] = 'Y'
    dim_symbol.to_sql("dim_symbol", engine, if_exists="append", index=False)

    # dim_date
    dim_date = pd.DataFrame({
        "full_date": pd.to_datetime(df_final['run_timestamp']).dt.date,
        "day": pd.to_datetime(df_final['run_timestamp']).dt.day,
        "month": pd.to_datetime(df_final['run_timestamp']).dt.month,
        "year": pd.to_datetime(df_final['run_timestamp']).dt.year,
        "quarter": pd.to_datetime(df_final['run_timestamp']).dt.quarter
    }).drop_duplicates()
    dim_date.to_sql("dim_date", engine, if_exists="append", index=False)

    # 5. Load Fact Table
    fact_cols = [
        "symbol","openPrice","lowPrice","highPrice","lastPrice",
        "volume","bidPrice","askPrice","at","run_timestamp"
    ]
    fact_market_data = df_final[fact_cols]
    fact_market_data.to_sql("fact_market_data", engine, if_exists="append", index=False)
