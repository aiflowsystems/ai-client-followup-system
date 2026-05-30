# AI Client Follow-Up System

An AI-powered automation tool that tracks lead status, generates follow-up messages, and creates centralized follow-up reports based on business rules.

## Features

- Read lead data from CSV files
- Track client response status
- Generate follow-up messages automatically
- Skip leads that have already replied
- Apply different follow-up strategies based on elapsed time
- Organize follow-up messages into dedicated folders
- Generate centralized follow-up reports

## Technologies Used

- Python
- OpenAI API
- CSV Processing
- Pathlib
- File Handling
- Business Automation
- Workflow Logic

## Workflow

1. Read lead data from `leads.csv`
2. Check lead status
3. Check days since last contact
4. Decide appropriate follow-up action
5. Generate follow-up messages
6. Save follow-up files
7. Generate a master report

## Example Input

```csv
company,status,last_contact_days
Acme Corp,no_reply,7
TechFlow,no_reply,14
DataWorks,replied,3
```

## Business Rules

### Replied

```text
Skip Follow-Up
```

### No Reply + 7 Days

```text
Generate Standard Follow-Up
```

### No Reply + 14 Days

```text
Generate Stronger Follow-Up
```

## Example Output

```text
Saved: followups/Acme Corp.txt
Saved: followups/TechFlow.txt
Skipped: DataWorks already replied.
```

## Example Report

```text
AI Follow-Up Report

Acme Corp - Follow-up generated
TechFlow - Follow-up generated
DataWorks - Skipped (already replied)
```

## Project Structure

```text
ai-client-followup-system/
│
├── main.py
├── leads.csv
├── README.md
├── .gitignore
│
├── followups/
│   ├── Acme Corp.txt
│   └── TechFlow.txt
│
└── master_report.txt
```

## Future Improvements

- CRM integration
- Email delivery automation
- Lead scoring
- Multiple follow-up stages
- Contact history tracking
- Dashboard reporting
- Scheduled follow-up execution

## Author

Built by aiflowsystems