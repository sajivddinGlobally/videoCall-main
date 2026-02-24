import requests

def get_country(ip):
    try:
        res = requests.get(f"https://ipapi.co/{ip}/json/").json()
        return res.get("country_name", "Unknown")
    except:
        return "Unknown"
