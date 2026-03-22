import requests

access_token = 'your_token_here'
room_id = 'your_room_id' # ID комнаты, полученный при создании или листинге
url = 'https://webexapis.com/v1/rooms/{}/meetingInfo'.format(room_id)

headers = {
    'Authorization': 'Bearer {}'.format(access_token),
    'Content-Type': 'application/json'
}

res = requests.get(url, headers=headers)
print(res.json())