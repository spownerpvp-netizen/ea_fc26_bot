import requests

url = "https://floors.atmtd.com/floors.json?dist=vntsm"

resp = requests.get(url)
print("HTTP status:", resp.status_code)

try:
    data = resp.json()
    print("JSON ricevuto:", data)
except ValueError:
    print("Risposta non JSON o decodifica fallita")
    print("Raw text:", resp.text[:500])
