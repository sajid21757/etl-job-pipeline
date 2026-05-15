import requests

def fetch_jobs():
    url = "https://remoteok.com/api"
    response = requests.get(url)
    data = response.json()
    
    jobs = []
    for job in data[1:]:
        jobs.append({
            "company": job.get("company"),
            "position": job.get("position"),
            "location": job.get("location"),
            "date": job.get("date")
        })
    
    return jobs

if __name__ == "__main__":
    print(fetch_jobs())