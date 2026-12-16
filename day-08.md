# Day 8

Learned: an API lets one program ask another for data. urlopen sends a GET request, and json.loads turns the JSON reply into a dictionary.
Broke: pasted the URL without url = and quotes (SyntaxError), then requested a user that does not exist (HTTP 404).
Fixed: put the URL in quotes, and used try/except HTTPError to handle the 404.
