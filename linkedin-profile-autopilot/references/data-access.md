# Data needed for a full profile, and how to get access

Run this before the profile builder (`profile-builder.md`). Goal: find every needed fact with the fewest permission prompts and the least access.

## 1. What a complete profile needs

| Section | Data needed | Best source |
|---|---|---|
| Intro | full name, pronouns (optional), city, target titles, industry | user, resume |
| Photo, banner | head-and-shoulders photo; brand text | user's photo folder (ask) |
| Headline, About | career story, top 3 proofs with numbers, target role words | fact base + postings |
| Experience | each job: exact title, employer, city, start/end month-year, employment type, 3 to 5 results | resumes, offer letters, pay stubs (dates only), past chats |
| Education | school, degree, major/minor, dates, honours | transcripts, diplomas |
| Licences & certifications | name, issuer, issue/expiry date, credential ID or URL (only if the user wants it public) | certificates, Credly |
| Skills | 30 to 50 skills with evidence | jobs, certificates, postings |
| Projects, Featured | project name, link, result | portfolio, GitHub, decks, articles |
| Languages | language + level | user (`[CONFIRM]`) |
| Volunteering, awards, publications | name, org, date | documents, user |
| Recommendations | 2 to 5 people to ask | user, past coworkers |
| Targets | 5 to 10 postings, locations, work authorization | job alerts, tracker, browser |
| Contact | professional email, website | user |

## 2. Where the data usually is

| Place | Typical files | Access tool |
|---|---|---|
| Computer folders: Desktop, Documents, Downloads, iCloud Drive / OneDrive | resume*, cv*, cover*, offer*, certificate*, cert*, transcript*, diploma*, `Basic_LinkedInDataExport*.zip`, `Profile.pdf`, portfolio decks | device folder access (read-only), file search |
| Email (Gmail, Outlook) | offer letters, certificate emails, course completions, recruiter messages | email connector (search, read) |
| Cloud drives (Google Drive, OneDrive, Dropbox) | resumes, transcripts | drive connector |
| Past AI chats and memory | resume work, interview prep, career plans | past-chat search / memory tools; or exports |
| Web | current LinkedIn, GitHub, portfolio, Credly | browser (signed in by user) |
| Job tools | job-application-autopilot `my-data/` | already in workspace |

## 3. Permission flow (ask once, minimal, read-only)

1. **Inventory** the tools that exist in this session: device file tools, email, drive, calendar, past-chat search, memory, browser. Do not ask for a tool that is not there; say which connector would help.
2. **Plan**: build a table — data item → place → tool → access type (read-only). Show it to the user.
3. **Ask one time** for the full minimal set. Group folder requests in one prompt (for example Desktop, Documents, Downloads; read-only). Give one sentence why.
4. Never request credential folders (keychains, `.ssh`, password-manager data), system folders, or the whole home folder unless the user asks.
5. If the user says no or does not answer, do not ask again. Offer uploads instead.
6. **Search by name first** (patterns above, plus employer names), then open only the matches. Show the file list before reading many files.
7. Copy matching files into `my-data/linkedin/sources/`; do not change or delete the originals.
8. Email/drive: search with narrow queries ("offer letter", "certificate", "transcript", "resume", employer names). Read only matching messages. Never send, forward, label or delete.
9. Past chats: search for career terms; record chat links as sources. Treat AI suggestions as unconfirmed.
10. **Log** every place searched and every file used in `my-data/linkedin/sources-log.md`, so the user can see what was read.

## 4. Privacy filter (before synthesis)

Remove from extracted text: government ID numbers, bank/card numbers, home address, date of birth, health, family, immigration and pay details (keep pay only if the user wants it for job-application-autopilot; never on LinkedIn). Keep only what the profile needs.
