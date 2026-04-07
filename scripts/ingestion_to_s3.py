import yfinance as yf
import pandas as pd
import boto3
import os
import io
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

BUCKET_NAME = os.getenv('BUCKET_NAME')
TICKERS = ["PETR4.SA", "VALE3.SA", "ITUB4.SA"]

def run_ingestion():
    s3 = boto3.client(
        's3',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_REGION')
    )
    
    for ticker in TICKERS:
        print(f"Extraindo histórico de {ticker}...")
        df = yf.download(ticker, period="30d", interval="1d")
        
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        
        df.reset_index(inplace=True)
        df['ticker'] = ticker 

        for data_pregao in df['Date'].unique():
            data_str = pd.to_datetime(data_pregao).strftime('%Y-%m-%d')
            df_diario = df[df['Date'] == data_pregao].copy()
            
            buffer = io.BytesIO()
            df_diario.to_parquet(buffer, index=False, engine='pyarrow')
            
            s3_key = f"raw/date={data_str}/{ticker}.parquet"
            
            s3.put_object(Bucket=BUCKET_NAME, Key=s3_key, Body=buffer.getvalue())
            print(f"Enviado: {s3_key}")

if __name__ == "__main__":
    run_ingestion()