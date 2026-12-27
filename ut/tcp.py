import requests
def req(url):
    try:
        request = requests.get(f"https://{url}")
        print(request.status_code)
        print(request)
    except Exception as error:
        print(error)
