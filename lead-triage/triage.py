
import json


def check_enquiry(text):
    text = text.strip()

    if text == "":
        return "Please paste an enquiry."

    if len(text) > 2000:
        return "Enquiry too long (max 2,000 characters)."

    return "ok"


def validate_reply(text):
    try:
        data = json.loads(text)

        if not isinstance(data, dict):
            print("Invalid response: expected a dictionary.")
            return None

        score = data.get("score")

        if isinstance(score, bool):
            print("Invalid score.")
            return None

        if not isinstance(score, (int, float)):
            print("Invalid score.")
            return None

        if score < 0 or score > 100:
            print("Score must be between 0 and 100.")
            return None

        return data

    except json.JSONDecodeError:
        print("Invalid JSON.")
        return None


def categorise(score):
    if score >= 70:
        return "hot"
    elif score >= 40:
        return "warm"
    else:
        return "cold"


def is_approved(answer):
    return answer.strip().lower() == "approve"


def fake_ai(enquiry):
    if "BADJSON" in enquiry:
        return "this is not json"

    if "BADSCORE" in enquiry:
        return '{"score": 150, "reason": "x", "reply": "x"}'

    return '{"score": 82, "reason": "Clear request with a deadline", "reply": "Thanks for your enquiry. We will call you tomorrow."}'


def main():
    enquiry = input("Paste an enquiry: ")

    status = check_enquiry(enquiry)

    if status != "ok":
        print(status)
        return

    data = validate_reply(fake_ai(enquiry))

    if data is None:
        return

    score = data["score"]

    if len(enquiry.split()) < 3:
        score = min(score, 39)

    category = categorise(score)

    print("Score:", score)
    print("Category:", category)
    print("Reason:", data.get("reason", "No reason given"))
    print("Suggested reply:", data.get("reply", "No reply drafted"))

    answer = input("Type approve to send: ")

    if is_approved(answer):
        print("Reply sent (simulated)")
    else:
        print("Reply rejected. Nothing sent.")


if __name__ == "__main__":
    main()
