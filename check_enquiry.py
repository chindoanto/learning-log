def check_enquiry(text):
    if not text.strip():
        return "Please paste an enquiry."
    elif len(text) > 2000:
        return "Enquiry too long (max 2,000 characters)."
    else:
        return "ok"

print(check_enquiry(""))
print(check_enquiry("   "))
print(check_enquiry("Hello, I need a quote"))
print(check_enquiry("a" * 2000))
print(check_enquiry("a" * 2001))
