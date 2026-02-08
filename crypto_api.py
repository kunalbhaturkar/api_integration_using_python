"""
API Integration using Python
Codveda Internship Project
Author: Kunal Dhananjay Bhaturkar
"""

import requests

url = "https://api.github.com"

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        data = response.json()
        print("API Connected Successfully")
        print("GitHub API URL:", data["current_user_url"])
    else:
        print("API request failed with status code:", response.status_code)

except Exception as e:
    print("API Error Occurred")
    print("Reason:", e)