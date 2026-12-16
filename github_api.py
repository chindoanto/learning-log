import json
from urllib.request import urlopen
from urllib.error import HTTPError

url = "https://api.github.com/users/chindoanto"

try:
    with urlopen(url) as response:
        text = response.read().decode("utf-8")
    data = json.loads(text)
    print(data["login"])
    print(data["public_repos"])
    print(data.get("followers", "unknown"))
except HTTPError as error:
    print("Request failed with code:", error.code)
