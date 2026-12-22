import pandas as pd
from sqlalchemy import create_engine

url = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv'
engine = create_engine('postgresql+psycopg://root:root@localhost:5432/ny_taxi')

df = pd.read_csv(url)
df.to_sql(name='zones', con=engine, if_exists='replace', index=False)
print(f'Loaded {len(df)} rows into zones')