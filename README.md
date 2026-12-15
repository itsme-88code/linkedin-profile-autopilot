# LinkedIn Profile Autopilot — AI Agent Skill to Build and Optimize a LinkedIn Profile, Audit & Personal Branding

**Audit, score and rewrite your LinkedIn profile against real job postings, update it live in your browser with backup and approval gates, get found by recruiters and AI search, and run a 30/60/90-day content and networking plan.**

An open-source [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for Claude (and other agents that read `SKILL.md`). Made by a job seeker, for the community. Pairs with [Job Application Autopilot](https://github.com/itsme-88code/job-application-autopilot).

`linkedin` · `linkedin-profile` · `linkedin-optimization` · `personal-branding` · `recruiter-search` · `ats-keywords` · `ai-agent` · `claude-skill` · `job-search` · `career`

---

## Why this skill

Most LinkedIn prompts give generic tips. This skill does the work, safely:

| Feature | What it does |
|---|---|
| **Build a full profile from any data** | Asks once for minimal read-only access, then collects resumes, certificates, transcripts, offer letters, email, cloud and local files, old LinkedIn exports and **past AI chat history** (Claude, ChatGPT, Gemini). Synthesizes a sourced fact base with confidence levels and conflicts, then writes every section. |
| **Audit + score** | Scores your profile 0–10 for each target role, with a facts table and the top 5 fixes. |
| **Keyword gap analysis** | Compares your profile with 5–10 real target postings (`scripts/keyword_gap.py`) and shows which words to add and where. |
| **Rewrite** | Headline (3 options), About, experience bullets, skills (add / delete / pin), Featured and banner text — checked against LinkedIn's character limits (`scripts/char_check.py`). |
| **Live browser edits** | Backs up every section first, turns off "share profile updates", edits one section at a time, and verifies each field on the live profile. |
| **Approval gates** | You approve the edit pack. Every deletion and every outreach batch needs its own "yes". |
| **Recruiter + AI search visibility** | Open to Work (recruiters only), custom URL, public profile, and a checklist so AI assistants and Google describe you correctly. |
| **Content + networking plan** | 30/60/90-day plan, post drafts, invitation and recruiter notes, recommendation requests — sent only after your approval, at human pace, and logged. |
| **Honest by design** | Never adds a job, skill, licence or number you don't hold. Guesses are flagged `[CONFIRM]`. |
| **Evidence labels** | Advice is tagged *Official* (LinkedIn), *Recruiter practice* or *Opinion*, so you know what is proven. |
| **Learns** | Keeps lessons and weekly metrics; re-scores monthly. |

## Install

**Claude (app):** download this repo as ZIP, zip the `linkedin-profile-autopilot/` folder, and upload it in Settings → Capabilities → Skills.

**Claude Code:**

```bash
git clone https://github.com/itsme-88code/linkedin-profile-autopilot
cp -r linkedin-profile-autopilot/linkedin-profile-autopilot ~/.claude/skills/
```

For live edits, use a browser tool such as Claude in Chrome, signed in to your own LinkedIn.

## Quick start

> "Audit my LinkedIn for Financial Analyst roles in Toronto. Here are 6 postings. Then give me the edit pack."

> "Build my LinkedIn from scratch. Use my resumes, certificates and my past AI chats."

> "Apply the approved edit pack to my live LinkedIn profile and verify it."

> "Make my 30-day LinkedIn networking plan and draft this week's posts and invitations."

## How it works

1. **Intake** — target roles, locations, postings, autonomy level.
2. **Read + backup** — every section saved to `my-data/linkedin/backup-DATE.md`.
3. **Keyword gap** — postings vs profile.
4. **Audit + score** — per target role.
5. **Edit pack** — exact text, exact order; deletions listed apart.
6. **Approve** → **edit live** → **verify**.
7. **Visibility settings** and AI search checklist.
8. **Content + networking** — drafts → your approval → sent one by one → logged.
9. **Learn** — lessons, metrics, monthly re-score.

## Files

```
linkedin-profile-autopilot/
├── SKILL.md                      # the workflow (short; details in references)
├── references/
│   ├── data-access.md            # what a full profile needs, where it is, permission flow
│   ├── profile-builder.md        # mixed sources → fact base → analysis → profile
│   ├── ranking-factors.md        # what LinkedIn and recruiters rank, with evidence levels
│   ├── section-limits.md         # character limits and display cut-offs
│   ├── audit-template.md
│   ├── edit-pack-template.md
│   ├── browser-playbook.md       # read pass, edit pass, known problems
│   ├── visibility-ai-search.md   # Open to Work, public profile, AI search
│   └── content-networking.md     # 30/60/90 plan, caps, templates
├── scripts/
│   ├── extract_text.py           # PDF, DOCX, HTML, JSON, ZIP export → text
│   ├── history_search.py         # career facts from ChatGPT/Claude/Gemini exports
│   ├── keyword_gap.py            # postings vs profile keyword table
│   └── char_check.py             # field limit checker
└── templates/                    # intake, example draft, logs, calendar, metrics
```

Your data stays in `my-data/` (git-ignored).

## Responsible use

- LinkedIn's User Agreement prohibits bots and automated activity. This skill works in **your own browser, at human pace, one action at a time, only after your approval**, with low weekly caps. It does not scrape other members. You are responsible for how you use your account.
- The skill never types passwords or security codes.
- Nothing here guarantees views, ranking or jobs.

## Contributing

Issues and pull requests are welcome — especially updates when LinkedIn changes limits or settings (please include a source link).

## License

MIT © 2026 Jaiteg Singh Dardi
