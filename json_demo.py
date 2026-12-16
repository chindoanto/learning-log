import json

lead = {"name": "Tim", "budget": 6000, "urgency": "high"}

text = json.dumps(lead)
print(text)
print(type(text))

back = json.loads(text)
print(back["budget"] + 1000)
print(type(back))

bad = '{"name": "Tim"}'
print(json.loads(bad))
