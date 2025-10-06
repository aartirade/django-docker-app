import requests

def test_home():
    r = requests.get("http://localhost:8000/")
    assert r.status_code == 200
    print("Django API Working")
