import csv
import os
from pathlib import Path
from openai import OpenAI

client = OpenAI()

Path("followups").mkdir(exist_ok=True)
master_report_lines = []

with open("leads.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        company = row["company"]
        status = row["status"]
        days = int(row["last_contact_days"])

        if status == "replied":
            print(f"Skipped: {company} already replied.")
            master_report_lines.append(f"{company} - Skipped (already replied)")
            continue

        if days >= 7:
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are a professional B2B sales assistant specializing in AI automation solutions. Write short, concise follow-up emails."},
                        {"role": "user", "content": f"Write a personalized follow-up email to '{company} Team'. They haven't replied in {days} days. Keep it under 4 paragraphs. Sign off as 'Best regards, Adam'."}
                    ]
                )
                message = response.choices[0].message.content
            except Exception:
                message = f"Hello {company} Team,\n\nI wanted to follow up on my previous message regarding AI automation opportunities.\n\nBest regards,\nAdam"
        else:
            print(f"Not ready for follow-up: {company}")
            master_report_lines.append(f"{company} - Not ready for follow-up")
            continue

        output_file = Path("followups") / f"{company}.txt"

        with open(output_file, "w", encoding="utf-8") as out_file:
            out_file.write(message)

        print(f"Saved: {output_file}")
        master_report_lines.append(f"{company} - Follow-up generated")

report_content = "AI Client Follow-Up Report\n\n" + "\n".join(master_report_lines)

with open("master_report.txt", "w", encoding="utf-8") as report_file:
    report_file.write(report_content)

print("AI Follow-up report generated successfully.")
