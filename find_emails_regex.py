"""Experiment 7: Find email patterns using regular expressions."""
import re

text = """
Contact us at support@example.com or sales.team@company.co.in.
Invalid examples: user@, @website.com, and name@domain.
"""

email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
emails = re.findall(email_pattern, text)

print("Text:")
print(text)
print("Email addresses found:")
for email in emails:
    print(email)
