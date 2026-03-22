import requests
import json

access_token = 'your_token_here'
url = 'https://webexapis.com/v1/people'

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

params = {
    'email': 'user@example.com' # Замените на реальный email пользователя
}

res = requests.get(url, headers=headers, params=params)
print(json.dumps(res.json(), indent=4))

# Дополнительный шаг для получения деталей по ID (из Части 4, Шаг 3)
# person_id = 'id_из_предыдущего_запроса'
# url_id = 'https://webexapis.com/v1/people/{}'.format(person_id)
# res_id = requests.get(url_id, headers=headers)
# print(json.dumps(res_id.json(), indent=4))