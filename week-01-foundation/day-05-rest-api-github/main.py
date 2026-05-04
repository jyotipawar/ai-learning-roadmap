# main.py
# Purpose: Learn REST API basics and JSON response handling

import json
import requests


def call_github_api():
    url = "https://api.github.com"
    
    try:
        response = requests.get(url,timeout=10)
        
        print("Status Code:", response.status_code)
        
        if response.status_code == 200:
            data = response.json()
            return data
        
            print("API response converted to Python dictionary")
            print("Current user URL:", data["current_user_url"])
            print("User search URL:", data["user_search_url"])
        else:
            print("API call failed")
        return None
        
    except requests.exceptions.Timeout:
        print("Request timed out. Please check your internet connection.")
        return None
        
    except requests.exceptions.ConnectionError:
        print("Connection error. Please check network connection or VPN")
        return None
        
    except requests.exceptions.RequestException as error:
        print("Unexpected API error:", error)
        return None
       
     
        
def save_json_data_into_file(data, file_name):
    try:
        with open(file_name,"w") as file:
            json.dump(data, file, indent=4)
        
        print("Data saved to",file_name)
    except OSError as error:
        print("File save failed.", error)
        
def display_api_summary(data):
    print()
    print("GitHub API Summary")
    print("------------------")
    print("Current User URL:", data.get("current_user_url"))
    print("Current User Authorizations HTML URL:", data.get("current_user_authorizations_html_url"))
    print("Repository URL:", data.get("repository_url"))
    print("User Search URL:", data.get("user_search_url"))
    
    
github_data=call_github_api()

if github_data is not None :
    save_json_data_into_file(github_data, "github_api_response.json")
    display_api_summary(github_data)

