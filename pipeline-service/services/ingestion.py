import requests

def fetch_all():
    url = "http://mock-server:5000/api/customers"
    page = 1
    limit = 10
    all_data = []

    while True:
        res = requests.get(url, params={"page": page, "limit": limit})
        data = res.json()["data"]

        if not data:
            break

        all_data.extend(data)

        if len(data) < limit:
            break

        page += 1

    return all_data