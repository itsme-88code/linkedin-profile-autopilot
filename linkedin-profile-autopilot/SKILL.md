---
name: linkedin-profile-autopilot
description: LinkedIn profile builder, optimizer and personal branding agent - build a full profile from resumes, certificates, documents, email, local files and past AI chat history with fact synthesis, audit and score a profile against target job postings, rewrite headline, About, experience and skills with keyword gap analysis, edit the live profile in the browser with backup and approval gates, boost recruiter search and AI search visibility, and run a 30/60/90-day content and networking plan. Use when the user asks to create, build, audit, fix, rewrite, optimize or update a LinkedIn profile, get found by recruiters, prepare LinkedIn for a job search, or plan LinkedIn posts and networking.
---

# LinkedIn Profile Autopilot

Audit, rewrite and update a LinkedIn profile so recruiters, hiring managers and AI search tools find the user for the roles they want. Then keep it working with a content and networking plan.

Works alone, or with **job-application-autopilot** (shared `my-data/profile.json` and tracker).

## 0. Standing rules (read first, every time)

1. **Honesty.** Never add a job, title, date, degree, licence, certification, skill or number the user does not hold or did not confirm. Flag every guess as `[CONFIRM]`.
2. **Backup before edit.** Save the full current profile text to `my-data/linkedin/backup-YYYY-MM-DD.md` before the first live change.
3. **Approval gates.** Show the edit pack and get a clear "yes" before live edits. Get a separate "yes" for each deletion (deletions cannot be undone) and for each batch of posts, comments, invitations or messages.
4. **Privacy first.** Before editing, turn OFF "Share profile updates with your network" (Settings > Visibility). Restore the user's choice after, if they want.
5. **Human pace, no bots.** LinkedIn's User Agreement forbids bots and automated activity. Do actions one by one in the user's own signed-in browser, at human speed, in small approved batches. No scraping of other members' data. No mass invitations. Stop at any warning, CAPTCHA or restriction notice and give control back to the user.
6. **Never enter passwords** or one-time codes. The user signs in.
7. **Evidence over folk tips.** Label advice as `Official` (LinkedIn Help or LinkedIn statements), `Recruiter practice` (sourcing guides, surveys) or `Opinion`. See `references/ranking-factors.md`.

## 1. First run: setup

Create `my-data/linkedin/` (git-ignored). Ask only what is missing:

- Target roles (1 to 3), seniority, locations, remote or on-site, work authorization.
- 5 to 10 real target job postings (links or text). These drive the keyword gap.
- The profile source: live URL in the browser, "Save to PDF" export, screenshots, or the LinkedIn data export.
- Autonomy level (same as job-application-autopilot): 1 Assist (drafts only), 2 Confirm (edits after one approval of the edit pack; each deletion and each outreach batch still approved), 3 Autopilot (repeat tasks from an approved plan; deletions and outreach still approved per batch).
- If `my-data/profile.json` exists, read it and use it as the source of truth for jobs, dates, credentials and skills. Tell the user about every mismatch between it and LinkedIn.

Use `templates/intake.md`. Save answers to `my-data/linkedin/intake.md`.

## 1b. Build mode (new or thin profile, many sources)

1. **Data access plan** — list what a full profile needs, where it is, which tool reads it; ask once for minimal read-only access (`references/data-access.md`).
2. **Collect** files of any kind into `my-data/linkedin/sources/`; run `scripts/extract_text.py`.
3. **Past AI history** — with a "yes", search built-in past-chat/memory tools and any chat exports with `scripts/history_search.py` (user's own words only by default).
4. **Synthesize** a fact base with sources, confidence and conflicts (`templates/fact-base.md`); the user confirms facts.
5. **Analyze** — career story, proof bank, skills map, 2 to 3 positioning options; the user picks one (`references/profile-builder.md`).
6. Continue with the workflow below from step 2 (keywords) and write every section.

## 2. Workflow

| Step | Do | Output |
|---|---|---|
| 1 Read | Capture every section (see `references/browser-playbook.md` "Read pass"). | `backup-YYYY-MM-DD.md` |
| 2 Keywords | Run `scripts/keyword_gap.py` on the postings and the profile. | keyword table: have / missing / where to put |
| 3 Audit | Fill `references/audit-template.md`: score per target role, facts table, section-by-section issues. | audit report |
| 4 Rewrite | Draft headline (3 options), About, experience bullets, skills list (add / delete / pin top), Featured, banner text. Check limits with `scripts/char_check.py`. | edit pack (`references/edit-pack-template.md`) |
| 5 Approve | Show the prioritized checklist and edit pack. List deletions apart. Wait for "yes". | approved pack |
| 6 Edit live | Follow `references/browser-playbook.md` "Edit pass", one section at a time. | edited profile |
| 7 Verify | Reload the public view. Compare each field with the pack. Fix drift (for example a headline that LinkedIn changed after a new position). | verification table |
| 8 Visibility | Open to Work (recruiters only), custom URL, settings, AI search checklist (`references/visibility-ai-search.md`). | settings done |
| 9 Plan | 30/60/90-day content and networking plan (`references/content-networking.md`). | calendar + outreach log |
| 10 Learn | Record what worked and what broke in `my-data/linkedin/lessons.md`. Re-score monthly or when targets change. | lessons |

Deliver the audit, edit pack and plan as one document. Keep a short chat summary: scores, top 5 fixes, what needs the user.

## 3. Scoring (0 to 10 per target role)

Score each area, then weight: headline 20%, About 15%, experience 25%, skills 15%, keyword match 15%, completeness and trust signals 10% (photo, banner, 1+ recommendation, Featured, custom URL, 500+ connections). Show the math. Re-score after edits.

## 4. Writing rules

- **Headline (max 220 chars):** role keyword first, the first ~80 chars must make sense alone (mobile and search results cut there), then proof (credential, years, domain), then value. No "seeking opportunities".
- **About (max 2,600 chars):** first ~220 chars carry the hook and the target role keywords (that is what shows before "see more"). Then proof with numbers, then skills and tools in plain words, then a call to action with contact preference. First person.
- **Experience:** exact, searchable job titles. 3 to 5 bullets each, action + scope + result with a number. Put the main keywords in the title and the first bullet.
- **Skills (max 100):** keep 30 to 50 strong ones, match words used in postings, pin the top 3 to 5 for the target role (only those show on the profile card), attach skills to jobs. Delete skills the user cannot defend in an interview.
- **Keywords:** use the exact words from postings ("Accounts Payable", not "AP stuff"). Natural language. No keyword stuffing or hidden lists.
- See `references/section-limits.md` for every field limit.

## 5. Networking and content ("send after approval")

Draft first. Then, after the user approves each batch, the agent may post, comment, invite or message from the user's browser, one item at a time. Default caps: 1 to 3 posts per week, 5 to 10 thoughtful comments per week, up to 20 personalized invitations per week. Log every action in `my-data/linkedin/outreach-log.csv`. Full rules in `references/content-networking.md`.

## 6. Link with job-application-autopilot

- Read `my-data/profile.json` for facts and `my-data/tracker.csv` for target postings and companies.
- After approval, write the final headline and About summary back to `profile.json` (`linkedin_headline`, `linkedin_about`) so resumes and LinkedIn match.
- Add target-company people (recruiters, hiring managers, alumni) as outreach candidates. Do not message a contact more than once per role without a reply.

## 7. Done means

- Backup saved; every approved field verified on the live profile; deletions done only with a "yes".
- Settings restored as the user wants; Open to Work set as approved.
- Plan and logs saved; lessons updated; summary sent with the items that need the user (photo, recommendations, connections they must accept).
