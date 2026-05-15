from extract import fetch_jobs
from transform import transform_data
from load import load_data

def run_etl():
    jobs = fetch_jobs()
    df = transform_data(jobs)
    load_data(df)

if __name__ == "__main__":
    run_etl()