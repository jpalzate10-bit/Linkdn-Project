# Linkdn-Project
Explore scraping capabilities

## Tools

Two small stdlib-only helpers used to read LinkedIn public ("guest view") job pages that were saved locally with `curl`:

- `tools/html_to_text.py <file.html>`: strips scripts and styles and prints readable text, one block per line.
- `tools/linkedin_job_page.py <file.html>`: prints title, company, location, posted date, applicant count, job criteria and the first part of the description from a saved `https://www.linkedin.com/jobs/view/<id>/` page.

Run them with `python3 -I` on downloaded files. LinkedIn rate-limits guest pages (HTTP 429) after a handful of requests.
