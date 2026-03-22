import requests
import json

access_token = 'your_token_here'
url = 'https://webexapis.com/v1/rooms'

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

# Ограничиваем выдачу до 5 комнат для теста пагинации 
params = {'max': '5'}

res = requests.get(url, headers=headers, params=params)
print(json.dumps(res.json(), indent=4))

# Важно: В заголовках ответа 'Link' будет содержаться ссылка на следующую страницу данных
print("\nNext Page Link:", res.headers.get('Link'))