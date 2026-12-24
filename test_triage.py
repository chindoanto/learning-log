from triage import categorise, check_enquiry, validate_reply, is_approved

assert categorise(70) == "hot", "70 should be hot"
assert categorise(69) == "warm", "69 should be warm"
assert categorise(40) == "warm", "40 should be warm"
assert categorise(39) == "cold", "39 should be cold"
assert check_enquiry("") == "Please paste an enquiry."
assert check_enquiry("a" * 2000) == "ok"
assert check_enquiry("a" * 2001) == "Enquiry too long (max 2,000 characters)."
assert is_approved("Approve ") == True
assert is_approved("approved") == False
assert validate_reply("not json") is None
assert validate_reply('{"score": 101}') is None
assert validate_reply('{"score": true}') is None

print("All tests passed")
