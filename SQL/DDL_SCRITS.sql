CREATE DATABASE crypto_dw;
USE crypto_dw;

CREATE TABLE dim_symbol (
    symbol VARCHAR(20),
    baseAsset VARCHAR(20),
    quoteAsset VARCHAR(20),
    effective_date TIMESTAMP,
    expiry_date TIMESTAMP,
    current_flag CHAR(1)
);


CREATE TABLE dim_date (
    full_date DATE,
    day INT,
    month INT,
    year INT,
    quarter INT
);


CREATE TABLE dim_exchange (
    exchange_name VARCHAR(50),
    country VARCHAR(50),
    effective_date TIMESTAMP,
    expiry_date TIMESTAMP,
    current_flag CHAR(1)
);


CREATE TABLE fact_market_data (
    symbol VARCHAR(20),
    openPrice DECIMAL(20,8),
    lowPrice DECIMAL(20,8),
    highPrice DECIMAL(20,8),
    lastPrice DECIMAL(20,8),
    volume DECIMAL(30,10),
    bidPrice DECIMAL(20,8),
    askPrice DECIMAL(20,8),
    at BIGINT,
    run_timestamp TIMESTAMP
);
