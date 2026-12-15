# Day 6

Learned: a dictionary stores labelled data (key and value), and .get() avoids crashes on missing keys.
Broke: lead["email"] caused a KeyError.
Fixed: used lead.get("email", "No email").
