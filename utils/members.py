
import requests

from config.settings import TAIGA_TOKEN
import requests

# Replace these with your actual values
project_id = 16491003  # Your project ID
token = 'REDACTED'
base_url = 'https://api.taiga.io/api/v1'  # Base URL for the Taiga API

# Set up the headers for authentication
headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json'
}

# Construct the URL to get memberships for a specific project
url = f'{base_url}/memberships?project={project_id}'

# Send a GET request to the memberships endpoint
response = requests.get(url, headers=headers)

# Check if the request was successful
if response.status_code == 200:
    memberships = response.json()
    print("Project Members:")
    for membership in memberships:
        # Each membership object contains information about the user and their role
        user_id = membership.get('user')
        role = membership.get('role')
        print(f"User ID: {user_id}, Role: {role}")
else:
    print(f"Error: {response.status_code} - {response.text}")