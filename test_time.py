import requests
try:
    response = requests.get("http://worldtimeapi.org/api/timezone/Asia/Kolkata")
    data = response.json()
    time_str = data['datetime'].split('T')[1][:5]
    print("The current time is", time_str)
except Exception as e:
    print("Error:", e)
