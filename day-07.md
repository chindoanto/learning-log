# Day 7

Learned: JSON is data written as text. json.dumps turns a dictionary into text, and json.loads turns it back.
Broke: json.loads failed with JSONDecodeError on text that used single quotes.
Fixed: rewrote the text with double quotes, which JSON requires.
