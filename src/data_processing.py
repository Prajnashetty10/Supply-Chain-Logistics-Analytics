import pandas as pd

def load_and_process_data(path):
    df = pd.read_csv(path)

    # Convert dates
    df['Dispatch_Date'] = pd.to_datetime(df['Dispatch_Date'])
    df['Expected_Date'] = pd.to_datetime(df['Expected_Date'])
    df['Delivery_Date'] = pd.to_datetime(df['Delivery_Date'])

    # Create features
    df['Delivery_Delay'] = (df['Delivery_Date'] - df['Expected_Date']).dt.days
    df['On_Time'] = df['Delivery_Delay'] <= 0

    df['Delivery_Time'] = (df['Delivery_Date'] - df['Dispatch_Date']).dt.days
    df['Delivery_Speed'] = df['Distance_km'] / df['Delivery_Time']

    return df