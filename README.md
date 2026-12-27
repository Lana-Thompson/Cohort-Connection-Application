# [Cohort Connection]

This application serves as a new way for multiple cohorts at the Marcy Labs School to connect with each other and collaborate inside/outside of Marcy Labs.

> **DELETE THIS BOX: How to use this template**
>
> This template is for any project you build with AI and will talk about in an interview (e6, TIAA and future partners). It works for **Software Engineering** and **Data Analytics** projects.
>
> **Two rules for the whole repo:**
> - Every **grey box** like this one is an instruction for you. Read it, follow it, then **delete it**.
> - Every **`[BRACKETED]`** phrase is a placeholder. Replace it with your own words.
>
> **Setup steps**
> 1. Click **Use this template → Create a new repository** (top of this page). Don't fork it.
> 2. **Name your repo after your project**, not "Interview_AI_Project_Template" (for example, `cohort-connect` or `incident-log-summarizer`). Add a one-line description. If you already created it with the template name, go to **Settings → General → Repository name** and rename it.
> 3. Make the repo **public** so interviewers can open it.
> 4. Clone it, then read the **SWE Fellow** or **DA Fellow** section under [Repo Structure](#repo-structure) and set up your folders.
> 5. Keep the [`ai/`](ai/) folder filled in **as you build**, not the night before. It is your interview prep.
>
> **Before you share the link, check off every item** (then delete this whole box, checklist included):
> - [ ] Repo renamed to your project's name, with a description
> - [ ] Every grey box deleted and every `[BRACKETED]` placeholder replaced
> - [ ] `LICENSE` has your name and the year
> - [ ] Example files deleted or replaced: `data/raw/sample_data.csv`, `src/example.py`, `tests/test_example.py`, `ai/images/workflow-example.svg` (if you didn't use it)
> - [ ] Every checklist in this repo, including this one, deleted
> - [ ] Unused folders deleted, and only your track's heading kept under [Repo Structure](#repo-structure) (SWE or DA)
> - [ ] `requirements.txt` lists only what your project uses
> - [ ] No API keys, passwords or private data committed (keep them in `.env`, which is ignored)
> - [ ] Tests pass: `pytest`
> - [ ] You opened the repo link in a private browser window to check that someone else can see it

---

## Stakeholder & Business Problem

> **DELETE THIS BOX:** Lead with people, not tools. In 3–5 sentences: who has the problem, what it costs them (time, money, missed help, outages, errors), and how you know. If you talked to real users or a stakeholder, say who (role, not name) and what they told you. Building a product? Name the **end user**: the people who use it directly or are affected by it. Doing an analysis? Name the **stakeholder** and the decision your analysis supports.

**Who it's for:** Fellows in The Marcy Lab School’s Software Engineering and Data Analytics fellowships

**The problem:** Within each cohort, students already form strong relationships and help each other regularly. Across cohorts, those connections are much weaker. Students miss chances to get help from people with different experience levels, different tracks, or simply different perspectives, and they have fewer ways to build friendships outside their immediate group.

**Why it matters:** When cross-cohort help and relationships don’t form, students spend more time stuck on problems they could have solved faster with the right peer and the school loses some of its the community strength that makes the fellowships work.

**What I learned from users or stakeholders:** I spoke with several fellows about what actually makes cross-cohort connection hard. One fellow pointed out that conflicting schedules make it difficult to talk or collaborate during school hours, so any solution needs to work around existing schedules rather than add more required meeting time. A second fellow said a scheduled collaboration time (during or after school) plus the ability to form study groups would make cross-cohort work more convenient. A third fellow emphasized that most students are focused on finishing assignments and already have other life responsibilities, so the tool must be optional, low-friction, and respectful of limited free time. I also noted that many students want to ask for help but don’t know who feels comfortable with a given topic, and that people want ways to connect personally, not only on Marcy-related work. These conversations shaped the priorities: make everything optional, support both academic help and lighter personal connection, and design around real schedules instead of assuming extra free time.

---

## Methodology

**Approach:** The Connective is a Python web app where fellows create a profile with the topics they can help with and their interests. They can ask questions on The Lifeline, which suggests up to three helpers (other cohorts first), set up study groups, and post on interest boards on The Spark Board.

**Steps:**
1. Asked fellows what makes cross-cohort connection hard.
2. Built profiles and the help board first, then study groups.
3. Added personal connection through interest boards.
4. Tested with pytest and by using the app, and fixed what broke.

**Tools and data:**
| Tool | What I used it for |
|---|---|
| Python and Streamlit | The app and its pages |
| SQLite | Saving accounts, questions, groups and posts |
| pytest | Automated tests |
| Claude | drafting code and tests and reviewing code|
| Grok| Planning the structure of the application, as well as features|
| ChatGPT| Planning and reviewing the user experience|

**Key decisions and trade-offs:**
| Decision | What I chose | What I didn't choose, and why |
|---|---|---|
| Connecting personally | Interest boards | Live chat: too much to build in the time |
| Interest matching | Removed it | Keeping a list of matches: it showed names but didn't get people talking and without live chat to support conversations it didn't seem necessary|
| Study time | Optional groups | Required sessions: fellows have busy schedules which often don't align with each other, having the option to join a study group at their convenience seemed much more inclusive.|
| Board access | Boards matching your interests | Every board for everyone: I wanted each board to feel like a smaller community of people with shared interests.|

## Takeaways

> **DELETE THIS BOX:** What the stakeholder or end user gets out of this, what it can't do yet, and what's next. For a **product**: what it lets people do now, and any result (people used it, time saved, questions answered). For an **analysis**: your top findings in plain words, what you recommend, and how confident you are. Use a number wherever you honestly can.

- **Stakeholder / End User Impact**
  - [Finding or outcome 1, with a number if you have one, e.g., "Matched 12 questions to fellows in other cohorts in the first week"]
  - [Finding or outcome 2]
  - [Recommendation or next action for them]
  - [How you know: tests, results or user feedback. See [Testing & Verification](#testing--verification).]
- **Limitations**
  - [What it doesn't do yet]
  - [What you haven't tested or verified]
  - [What you suspect but haven't confirmed, e.g., "may slow down past a few hundred users; not load-tested"]
- **Next Steps**
  - [The first thing you'd do next, and why that first]
  - [The second thing]

---

## How to Run

> **DELETE THIS BOX:** Someone who has never seen your repo should be able to run it from these steps alone. Test them on a fresh clone. Delete any step you don't need, and add your own.

**Requirements:** Python [3.11+] ([JavaScript projects: Node 20+; replace these steps with your `npm` steps])

```bash
# 1. Clone the repo
git clone https://github.com/[YOUR-USERNAME]/[YOUR-REPO-NAME].git
cd [YOUR-REPO-NAME]

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API keys (only if your project calls an AI model)
cp .env.example .env              # then paste your key into .env; never commit it

# 5. Run the project
[e.g., python src/main.py  |  jupyter notebook analysis/  |  uvicorn src.app:app --reload]

# 6. Run the tests
pytest
```

---

## Testing & Verification

> **DELETE THIS BOX:** Interviewers will ask "How do you know it works?" Answer it here. It's fine if AI helped you write tests, **as long as you can explain each one**: what it checks, why that matters, and what would break if the code were wrong. List your most important checks below and put the full detail in [`ai/validation.md`](ai/validation.md).
>
> - **SWE:** test functions and endpoints with normal input, bad input and edge cases (empty, missing, duplicate, very large).
> - **DA:** test your data and results: row counts, no unexpected missing values, valid ranges, no duplicate IDs, totals that match the source, a hand-checked calculation.

| What I checked | How (test or inspection) | Why it matters |
|---|---|---|
| [e.g., Empty input returns an error, not a crash] | [Test: `tests/test_app.py::test_empty_input`] | [Users will submit blank forms] |
| [e.g., No duplicate fellow IDs after cleaning] | [Test: `tests/test_data.py::test_no_duplicate_ids`] | [Duplicates would double-count people] |
| [e.g., Summary numbers match the raw file for one day] | [Inspection: compared by hand] | [Proves the grouping logic is right] |

**What isn't tested yet:** [Be honest. Interviewers respect this.]

---

## AI Use Throughout the Project

> **DELETE THIS BOX:** A short summary here; the detail lives in the [`ai/`](ai/) folder. Interviewers want to see that you **directed** the AI, **checked** what it produced and can **explain** the result. Name your tools and models.

**Tools and models:** [e.g., Claude Code with Sonnet for building; Opus for planning; ChatGPT for a second opinion on one bug]

**How I worked with AI:** [2–3 sentences. Full workflow: [`ai/workflow.md`](ai/workflow.md)]

**Why these tools:** [1–2 sentences. Full comparison: [`ai/model-comparison.md`](ai/model-comparison.md)]

**What AI got wrong, and how I caught it:** [One specific example. More in [`ai/validation.md`](ai/validation.md)]

**What I wrote or decided myself:** [The parts you own: the problem, the design, key decisions, specific code or analysis]

---

## Repo Structure

> **DELETE THIS BOX:** Read the section for your track below. **Keep only your track's heading and tree, delete the other one**, then edit your tree so it matches your repo exactly. Delete the grey boxes inside it too. Some projects use folders from both tracks; that's fine, just show what's really there.

### SWE Fellow

```
[YOUR-REPO-NAME]/
├── README.md
├── LICENSE
├── requirements.txt       # Python packages (JS: package.json instead)
├── .env.example           # Names of the secrets your project needs, no real values
├── .gitignore
├── pytest.ini
├── ai/                    # workflow.md, model-comparison.md, validation.md, images/
├── src/
│   ├── main.py            # [Entry point: starts the app or CLI]
│   ├── routes.py          # [API endpoints, if it's a web app]
│   ├── data_layer.py      # [Everything that reads or writes the database or files]
│   └── [other_module].py  # [e.g., matcher.py, ai_client.py]
└── tests/
    ├── test_routes.py
    └── test_data_layer.py
```

> **DELETE THIS BOX: Folders and interview tips for SWE Fellows**
>
> **Folders**
> - Put application code in `src/`, split into **modules with one job each**: `main.py` (starts the app), `routes.py` or `api/` (endpoints), `data_layer.py` or `db.py` (reads and writes data), `models.py` (data shapes), plus modules for your features (`matcher.py`, `ai_client.py`).
> - Keep the code that calls an AI model in its own module (for example `ai_client.py`) so you can swap models or fake it in tests.
> - `tests/` mirrors `src/`: one test file per module (`test_data_layer.py` tests `data_layer.py`).
> - Delete `data/` and `analysis/` if you didn't use them. Building in JavaScript? Use `package.json`, keep code in `src/`, and use Vitest or Jest.
>
> **Be ready to explain in an interview**
> - **The request flow:** what happens from a user's click to the database and back, naming the module at each step.
> - **Why you split the code this way:** what each module owns, and one design decision with the alternative you didn't choose.
> - **Errors and failure:** what happens with bad input, a missing record, or an AI or API call that fails or times out.
> - **Config and secrets:** why keys live in `.env`, never in the code.
> - **Tests:** which module each test covers, one edge case, and a test that caught a real bug.
> - **One AI-written function**, explained line by line in your own words.



## Author

**[YOUR NAME]** · [LinkedIn URL] · [Portfolio URL, optional]

Built as part of The Marcy Lab School Fellowship. Licensed under the [MIT License](LICENSE).
