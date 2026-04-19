def preprocess(df):
    import pandas as pd

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    df['Year'] = df['Date'].dt.year
    df['Day'] = df['Date'].dt.day

    return df