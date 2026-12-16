# Day 6

Learned: a dictionary stores labelled data (key and value), and .get() avoids crashes on missing keys.
Broke: lead["email"] caused a KeyError.
Fixed: used lead.get("email", "No email").
Broke: "High" with a capital H scored 50 instead of 90 because Python treats "High" and "high" as different text.
Fixed: used .lower() before comparing.
