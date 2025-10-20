import requests

response = requests.get('http://api.open-notify.org/astros.json')
json_data = response.json()

for this_person in json_data['people']:
    print(this_person['name'])
