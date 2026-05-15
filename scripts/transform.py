import pandas as pd

def transform_data(jobs):
    df = pd.DataFrame(jobs)
    
    df.dropna(inplace=True)
    df['date'] = pd.to_datetime(df['date'])
    
    return df