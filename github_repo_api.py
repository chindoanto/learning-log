import json
from urllib.request import urlopen
from urllib.error import HTTPError

url = "https://api.github.com/repos/chindoanto/learning-log"

try:
    with urlopen(url) as response:
        data = json.loads(response.read().decode("utf-8"))
    print(data["name"])
    print(data["description"])
    print(data["default_branch"])
    print(data["stargazers_count"])
except HTTPError as error:
    print("Request failed with code:", error.code)
