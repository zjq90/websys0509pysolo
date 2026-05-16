import requests

url = 'http://localhost:8000/api/auth/login'
data = {'username': 'admin', 'password': 'admin123'}

try:
    response = requests.post(url, data=data)
    print('Status:', response.status_code)
    if response.status_code == 200:
        print('登录成功!')
        json_data = response.json()
        print('Token:', json_data.get('access_token')[:50] + '...')
    else:
        print('错误:', response.text)
except Exception as e:
    print('Error:', e)
