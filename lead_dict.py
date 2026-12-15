leads = [
    {"name": "Tim", "budget": 6000, "urgency": "high"},
    {"name": "Sarah", "budget": 3000, "urgency": "low"},
    {"name": "Ade", "budget": 12000, "urgency": "medium"},
]

for lead in leads:
    if lead["urgency"]. lower() == "high":
        urgency_points = 80
    elif lead["urgency"]. lower() == "medium":
        urgency_points = 60
    else:
        urgency_points = 40

    if lead["budget"] >= 10000:
        budget_points = 20
    elif lead["budget"] >= 5000:
        budget_points = 10
    else:
        budget_points = 0

    print(lead["name"], urgency_points + budget_points)
