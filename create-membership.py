import requests

access_token = 'your_token_here'
room_id = 'your_room_id'
person_email = 'new-user@example.com' # Email того, кого вы добавляете
url = 'https://webexapis.com/v1/memberships'

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

params = {'roomId': room_id, 'personEmail': person_email}

res = requests.post(url, headers=headers, json=params)
print(res.json())