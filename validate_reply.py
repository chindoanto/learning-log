import json

def validate_reply(text):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        print("Sorry, the AI reply could not be read.")
        return None

    score = data.get("score")
    if (not isinstance(score, (int, float))) or score < 0 or score > 100:
        print("Sorry, the AI reply had no valid score.")
        return None    

    return data
print(validate_reply('{"score": 82, "reason": "ok", "reply": "Hi"}'))
print(validate_reply('not json'))
print(validate_reply('{"reason": "no score here"}'))
print(validate_reply('{"score": "high"}'))
print(validate_reply('{"score": 101}'))
print(validate_reply('{"score": 100}'))
print(validate_reply('{"score": 0}'))
print(validate_reply('{"score": -1}'))
