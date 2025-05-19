from utils.delete_webhooks_github import delete_all_github_webhooks
from utils.delete_webhooks_taiga import delete_all_taiga_webhooks
from utils.get_taiga_token import get_token
from config.settings import TAIGA_USERNAME, TAIGA_PASSWORD, WEBHOOK_URL_TAIGA, WEBHOOK_URL_GITHUB

import requests


def list_points(project_id, token):
    url = f"https://api.taiga.io/api/v1/search?project={project_id}"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()


def milestone_points(project_id, token):
    url = f"https://api.taiga.io/api/v1/milestones?project={project_id}"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()

def milestone_stats(project_id,milestone_id, token):
    url = f"https://api.taiga.io/api/v1/milestones/{milestone_id}/stats?project={project_id}"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()

token = "REDACTED"

pro_id = "1649607"

if __name__ == "__main__":
    # Get the token from Taiga
    
    print(milestone_stats(pro_id,"438046",token))
    
    
