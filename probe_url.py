import requests

users = ["prince.singh004"]
base_urls = [
    "https://codolio.com/profile/{}",
    "https://codolio.com/p/{}",
    "https://codolio.com/u/{}",
    "https://codolio.com/user/{}",
    "https://codolio.com/{}"
]

for user in users:
    print(f"Checking for user: {user}")
    for url_pattern in base_urls:
        url = url_pattern.format(user)
        try:
            r = requests.head(url, timeout=5)
            print(f"URL: {url} - Status: {r.status_code}")
            if r.status_code == 200:
                print(f"FOUND: {url}")
        except Exception as e:
            print(f"Error checking {url}: {e}")
