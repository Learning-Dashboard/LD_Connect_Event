from utils.delete_webhooks_github import delete_all_github_webhooks
from utils.delete_webhooks_taiga import delete_all_taiga_webhooks
from utils.get_taiga_token import get_token
from config.settings import TAIGA_USERNAME, TAIGA_PASSWORD, WEBHOOK_URL_TAIGA, WEBHOOK_URL_GITHUB

import requests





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
    
    total_points = resp.json().get("total_points")
    sum_total_points = sum(total_points.values())
    closed_points = sum(resp.json().get("completed_points"))
    
    
    return sum_total_points, closed_points

token = "REDACTED"
pro_id = "1649607"

payload = {
    "username": TAIGA_USERNAME,
    "password": TAIGA_PASSWORD,
    "type": "normal",   
}


if __name__ == "__main__":
    # Get the token from Taiga
    # token = get_token(payload)
    print(milestone_stats(pro_id,"438046",token))

    
    
    
    
