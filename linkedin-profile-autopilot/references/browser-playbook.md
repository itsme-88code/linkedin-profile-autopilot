# Browser playbook (live LinkedIn)

Use the user's own signed-in browser (for example Claude in Chrome). Open a new tab. Work at human speed. Never type a password or code.

## Read pass (backup)

1. Open `linkedin.com/in/<handle>/`. Read the intro card: name, headline, location, current company, connections, Open to Work.
2. Open each "Show all" detail page and capture text:
   - `/details/experience/`, `/details/education/`, `/details/certifications/`, `/details/skills/`, `/details/languages/`, `/details/recommendations/`, `/details/featured/`, `/details/projects/`, `/details/volunteering-experiences/`.
3. Read About with "see more" expanded.
4. Save everything to `my-data/linkedin/backup-YYYY-MM-DD.md` with dates and the URL of each page.
5. Alternative sources if the browser is not available: "More > Save to PDF" from the profile, or Settings > Data privacy > Get a copy of your data (Profile, Positions, Skills files).

## Edit pass

1. Settings > Visibility > "Share profile updates with your network" → OFF (unless the user wants an announcement).
2. Edit in this order (least risk first): Intro (headline, location) → About → Experience → Education → Licences → Skills → Featured → Open to Work → Custom URL.
3. One section, one save. After each save: reload, read the field, compare with the pack, tick the status.
4. Experience bullets: paste plain text. Keep line breaks. Do not paste formatting.
5. Adding a new position: LinkedIn may offer to update the headline and to notify the network. Decline both. Re-check the headline after save.
6. Skills: add from the list; LinkedIn suggests standard names — pick the one that matches posting words. Pin the top skills on the Skills page ("Top skills" in the About card).
7. Deletions: only with a separate "yes" per item. Say "cannot be undone" in the ask.

## Known problems and fixes

| Problem | Fix |
|---|---|
| Headline replaced by a new job title | Restore the approved headline; verify. |
| Save button greyed out | A required field is empty (employment type, start date) — ask the user, do not guess. |
| Text pasted with odd characters | Retype bullets with plain "- ". |
| Rich editor drops line breaks | Use Shift+Enter between bullets. |
| "Something went wrong" | Wait, reload, retry once; then stop and report. |
| CAPTCHA, security check, "unusual activity" | Stop. Give control to the user. Do not retry. |
| Language proficiency, employment type, exact dates unknown | Mark `[CONFIRM]`; do not guess. |

## Verification table

| Field | Approved text | Live text | Match? |
|---|---|---|---|
