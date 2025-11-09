import os
import re

# Step 1: Define input and output file paths
input_file = "input.txt"
output_file = "emails_extracted.txt"

# Step 2: Check if input file exists
if not os.path.exists(input_file):
    print(f"❌ File '{input_file}' not found! Please create it first.")
else:
    # Step 3: Read content from input file
    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    # Step 4: Use regex to find all emails
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

    # Step 5: Remove duplicates (if any)
    unique_emails = sorted(set(emails))

    # Step 6: Write extracted emails to new file
    with open(output_file, "w", encoding="utf-8") as file:
        for email in unique_emails:
            file.write(email + "\n")

    print(f"✅ Extraction complete! {len(unique_emails)} unique emails saved to '{output_file}'.")
