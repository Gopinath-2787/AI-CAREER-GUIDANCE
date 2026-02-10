import requests

data = {
    "python": 1,
    "ml": 1,
    "web": 0,
    "design": 0,
    "gpa": 8.5
}

res = requests.post("http://127.0.0.1:5000/predict", json=data)

print(res.json())
