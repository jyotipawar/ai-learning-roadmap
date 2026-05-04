# main.py
# Purpose: Practice packages installed in virtual environment


import requests


def call_github_api():
    url = "https://api.github.com"

    response = requests.get(url)

    print("API call completed")
    print("Status code:", response.status_code)

    if response.status_code == 200:
        print("Success: GitHub API is reachable")
    else:
        print("Something went wrong")


call_github_api()