# Profile builder: from mixed sources to a complete profile

Use this when the user has no profile, a thin profile, or a lot of facts spread over many places.

## 1. Collect sources (ask once, accept anything)

| Source type | Examples | How to read |
|---|---|---|
| Career documents | resumes, CVs, cover letters, job offers, reference letters, performance reviews | `scripts/extract_text.py` |
| Proof | certificates, licences, transcripts, diplomas, award letters, badges (Credly links) | `extract_text.py`; images → read them visually |
| Online presence | old LinkedIn (PDF or data export ZIP), GitHub, portfolio site, company bio, articles, talks | browser read pass or WebFetch |
| Work output | project summaries, slide decks, reports, code READMEs, case studies | `extract_text.py` |
| Free text | voice notes (transcribed), "about me" notes, brain dumps, Q&A with the agent | save as `.md` |
| Past AI chats | the agent's own past-chat search or memory (if the platform has it); exports from ChatGPT, Claude, Gemini | see section 2 |
| Job targets | postings, job alerts, tracker from job-application-autopilot | `keyword_gap.py` |

Put files in `my-data/linkedin/sources/`. Run:

```bash
python3 scripts/extract_text.py my-data/linkedin/sources --out my-data/linkedin/text
```

## 2. Search past AI history (only with the user's "yes")

Ask before you search. Search only the user's own history.

**A. Built-in history tools.** If the agent has past-chat search or memory tools, search for career words: job titles, employers, "resume", "cover letter", "interview", "certification", "promotion", "project", "salary" (see the privacy rules before you keep pay data), and the target role names. Open only the chats that match. Note each chat's link and date as the source.

**B. Exports.** Ask the user to download their data:
- ChatGPT: Settings > Data controls > Export data → `conversations.json`
- Claude: Settings > Privacy > Export data → `conversations.json`
- Gemini: Google Takeout > "My Activity" (Gemini Apps) → HTML/JSON

Then run:

```bash
python3 scripts/history_search.py my-data/linkedin/exports/*.json --out my-data/linkedin/history-candidates.csv
# add --terms "Tesla,Red Seal,FP&A" for user-specific names
```

The script keeps **only the user's own messages** by default (what the user said). AI answers are often suggestions, not facts, so they are left out unless `--include-assistant` is set. Even then, an AI answer is never a fact until the user confirms it.

## 3. Synthesize into a fact base

Fill `templates/fact-base.md`, one fact per row:

| Field | Rule |
|---|---|
| category | identity, role, employer, dates, achievement (with number), skill, tool, credential, education, language, award, project, volunteer, preference (target role, location) |
| value | the fact in plain words |
| sources | every file or chat that supports it |
| confidence | **High** = official document (certificate, offer, transcript) or 2+ agreeing sources; **Medium** = one user-written source; **Low** = AI chat only, or old/unclear |
| status | `confirmed` / `[CONFIRM]` / `rejected` |

Rules:
1. **Conflicts:** when sources disagree (dates, titles), prefer official documents > recent resume > LinkedIn > chats. Show the conflict to the user; do not pick silently.
2. **Numbers:** keep only numbers the user wrote or confirmed. Never round up.
3. **Skills:** a skill counts if it appears in a job duty, project or credential, not only in a list.
4. **Dedupe:** merge the same job written in different ways ("Sr. Tech" = "Senior Technician").
5. **Gaps:** list missing items the profile needs (dates, locations, results, employment type) as questions.
6. **Privacy:** do not carry government ID numbers, account numbers, home address, health, family or immigration details into the fact base or the profile. Ask before you use pay data (never put it on LinkedIn).

## 4. Analyze

From the confirmed facts, produce:

- **Career story:** 2 to 3 lines — past → strength → target. This drives the headline and the About hook.
- **Proof bank:** the top 10 achievements with numbers, ranked by fit with the target postings.
- **Skills map:** skill → evidence (job or credential) → posting frequency (from `keyword_gap.py`).
- **Positioning options:** 2 to 3 angles (for example "technician moving to analytics" vs "technical analyst") with trade-offs. The user picks one.
- **Timeline check:** gaps over 6 months, overlaps, duplicates; suggest honest wording.

## 5. Build

With the chosen angle, write the full edit pack (all sections, `edit-pack-template.md`), then follow the normal approve → edit live → verify steps. For a new account, the user creates the account and signs in; the agent fills sections after that.

## 6. Keep it current

Save the fact base as the source of truth (`my-data/linkedin/fact-base.md`). When job-application-autopilot is used, sync confirmed facts to `my-data/profile.json`. Re-run the history search and the synthesis when the user adds new files or every 3 months.
