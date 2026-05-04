# AFOISOIMS

**Application for Freedom of Information – Statement of Intent (SOI) Information Management System**

A lightweight, browser-based web application for creating, viewing, editing, and managing SOI (Statement of Intent) records.

## Features

- **Submit SOI** – fill in the structured form to create a new Statement of Intent record.
- **View all records** – browse a searchable, filterable table of SOI submissions.
- **Edit records** – update any field of an existing record, including its status.
- **Delete records** – remove a record after confirmation.
- **Detail modal** – view the full details of any record in a pop-up.
- **Search & filter** – filter records by applicant name, reference number, or status.
- **Persistent storage** – all data is stored in the browser's `localStorage`.

## Getting Started

No build step or server required.  Open `index.html` directly in any modern browser:

```bash
open index.html   # macOS
xdg-open index.html   # Linux
start index.html  # Windows
```

## SOI Record Fields

| Field | Description |
|---|---|
| Reference Number | Unique identifier for the SOI (e.g. `SOI-2026-0001`) |
| Applicant Name | Full name of the applicant |
| Intent Type | Category: Application, Amendment, Withdrawal, Renewal, Other |
| Description | Detailed description of the intent |
| Date Submitted | Date the SOI was submitted |
| Status | Pending, Under Review, Approved, Rejected, or Withdrawn |

## Project Structure

```
AFOISOIMS/
├── index.html   # Main HTML page
├── styles.css   # Application styles
└── app.js       # Application logic (CRUD + localStorage)
```

