import requests
import json

access_token = 'your_token_here' # Ваш персональный токен [cite: 289]
room_id = 'your_room_id'        # ID созданной вами комнаты [cite: 290]
url = 'https://webexapis.com/v1/memberships'

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

# Параметр roomId обязателен для получения списка участников конкретного пространства [cite: 301]
params = {'roomId': room_id}

res = requests.get(url, headers=headers, params=params)
print(json.dumps(res.json(), indent=4))