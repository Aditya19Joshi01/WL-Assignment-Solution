import sys
import requests

BASE_URL = "http://localhost:8080"
AUTH_URL = f"{BASE_URL}/api/auth"
MOVIES_URL = f"{BASE_URL}/api/movies"

def get_token():
    resp = requests.post(
        AUTH_URL,
        json={"username": "username", "password": "password"},
    )
    resp.raise_for_status()
    return resp.json()["bearer"]

def get_movies(year):
    token = get_token()  # get fresh token for this year
    headers = {"Authorization": f"Bearer {token}"}
    page = 1
    count = 0

    while True:
        resp = requests.get(f"{MOVIES_URL}/{year}/{page}", headers=headers)

        if resp.status_code == 404:
            break  # no such page/year, stop

        if resp.status_code == 401:
            # token expired → fetch new token and retry same page
            token = get_token()
            headers = {"Authorization": f"Bearer {token}"}
            continue

        resp.raise_for_status()
        movies = resp.json()
        if not movies:
            break
        count += len(movies)
        page += 1

    return count

def main():
    years = sys.argv[1:]
    if not years:
        print("Usage: python client.py <year1> <year2> ...")
        return

    for year in years:
        count = get_movies(year)
        print(f"{year}: {count} movies")

if __name__ == "__main__":
    main()
