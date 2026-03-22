import requests
import json

access_token = 'your_token_here'
# Ссылка 'next' извлекается из заголовков (headers) предыдущего ответа
next_url = 'вставьте_ссылку_из_заголовка_Link_прошлого_скрипта'

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

# Здесь нам уже не нужны params, так как в ссылке next_url уже есть все токены пагинации
res = requests.get(next_url, headers=headers)
print(json.dumps(res.json(), indent=4))


''