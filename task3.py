import re

file = open("input.txt", "r")
text = file.read()
file.close()

emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)

out = open("output.txt", "w")
for email in emails:
    out.write(email + "\n")
out.close()

print("Task 3 completed ✔️ Emails extracted")