import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sensor_data(n_samples=1000):
    np.random.seed(42)
    
    data = {
        'timestamp': [datetime.now() - timedelta(seconds=i*5) for i in range(n_samples)],
        'temperature': np.random.normal(75, 10, n_samples),
        'pressure': np.random.normal(15, 3, n_samples),
        'vibration': np.random.normal(0.4, 0.2, n_samples),
        'humidity': np.random.normal(45, 8, n_samples),
        'rpm': np.random.normal(1200, 200, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    df['defect'] = (
        (df['temperature'] > 85) | 
        (df['pressure'] > 20) | 
        (df['vibration'] > 0.8)
    ).astype(int)
    
    noise = np.random.binomial(1, 0.05, n_samples)
    df['defect'] = df['defect'] ^ noise
    
    return df

def add_engineered_features(df):
    df = df.sort_values('timestamp').copy()
    
    for col in ['temperature', 'pressure', 'vibration']:
        df[f'{col}_rolling_mean'] = df[col].rolling(window=5).mean()
        df[f'{col}_rolling_std'] = df[col].rolling(window=5).std()
        df[f'{col}_lag1'] = df[col].shift(1)
        df[f'{col}_diff'] = df[col].diff()
    
    df = df.dropna()
    return df
