import psycopg2

def load_data(df):
    conn = psycopg2.connect(
        host="localhost",
        database="jobs_db",
        user="postgres",
        password="Abbasi123"
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id SERIAL PRIMARY KEY,
            company TEXT,
            position TEXT,
            location TEXT,
            date TIMESTAMP
        )
    """)

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO jobs (company, position, location, date)
            VALUES (%s, %s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()