text = input("Enter paragraph: ")
password = input("Enter password: ")

print("Words:", len(text.split()))
print("Characters:", len(text))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", text.count(" "))
print("Reversed:", text[::-1])

score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("Password Strength:", score, "/5")