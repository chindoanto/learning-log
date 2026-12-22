def is_approved(answer):
    return answer.strip().lower() == "approve"
print(is_approved("approve"))
print(is_approved("Approve "))
print(is_approved("APPROVE"))
print(is_approved("approved"))
print(is_approved("yes"))
print(is_approved(""))
