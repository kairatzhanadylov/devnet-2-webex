import requests
import json

# Замените 'your_token_here' на ваш реальный токен с сайта developer.webex.com
access_token = 'your_token_here' 
url = 'https://webexapis.com/v1/people/me'

headers = {
    'Authorization': 'Bearer {}'.format(access_token)
}

res = requests.get(url, headers=headers)
print(json.dumps(res.json(), indent=4))