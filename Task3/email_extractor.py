import re
from pathlib import Path

folder = Path(__file__).resolve().parent

input_file = folder / "input.txt"
output_file = folder / "emails.txt"


if not input_file.exists():

    with open(input_file, "w", encoding="utf-8") as file:
        file.write("""
Rahul: rahul@gmail.com
Amit: amit@yahoo.com
Priya: priya@gmail.com
Company: support@example.com
""")

    print("Sample input.txt created!")


with open(input_file, "r", encoding="utf-8") as file:
    text = file.read()


emails = re.findall(
    r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    text
)

emails = sorted(set(emails))


with open(output_file, "w", encoding="utf-8") as file:
    for email in emails:
        file.write(email + "\n")

print("Email Extraction Successful!")
print("Total Emails:", len(emails))

for email in emails:
    print(email)
