# The Connective
 
*Connecting beyond the familiar.* A platform that helps Marcy Lab fellows across cohorts help each other and connect.
 
---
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
> - [ x] Repo renamed to your project's name, with a description
> - [ x] Every grey box deleted and every `[BRACKETED]` placeholder replaced
> - [ x] `LICENSE` has your name and the year
> - [ x] Example files deleted or replaced: `data/raw/sample_data.csv`, `src/example.py`, `tests/test_example.py`, `ai/images/workflow-example.svg` (if you didn't use it)
> - [ x] Every checklist in this repo, including this one, deleted
> - [ x] Unused folders deleted, and only your track's heading kept under [Repo Structure](#repo-structure) (SWE or DA)
> - [ x] `requirements.txt` lists only what your project uses
> - [ x] No API keys, passwords or private data committed (keep them in `.env`, which is ignored)
> - [ x] Tests pass: `pytest`
> - [ x] You opened the repo link in a private browser window to check that someone else can see it

---

## Stakeholder & Business Problem
 
**Who it's for:** Fellows in The Marcy Lab School’s Software Engineering and Data Analytics fellowships
 
**The problem:** Within each cohort, students already form strong relationships and help each other regularly. Across cohorts, those connections are much weaker. Students miss chances to get help from people with different experience levels, different tracks, or simply different perspectives, and they have fewer ways to build friendships outside their immediate group.
 
**Why it matters:** When cross-cohort help and relationships don’t form, students spend more time stuck on problems they could have solved faster with the right peer and the school loses some of the community strength that makes the fellowships work.
 
**What I learned from users or stakeholders:** I spoke with several fellows about what actually makes cross-cohort connection hard. One fellow pointed out that conflicting schedules make it difficult to talk or collaborate during school hours, so any solution needs to work around existing schedules rather than add more required meeting time. A second fellow said a scheduled collaboration time (during or after school) plus the ability to form study groups would make cross-cohort work more convenient. A third fellow emphasized that most students are focused on finishing assignments and already have other life responsibilities, so the tool must be optional, low-friction, and respectful of limited free time. I also noted that many students want to ask for help but don’t know who feels comfortable with a given topic, and that people want ways to connect personally, not only on Marcy-related work. These conversations shaped the priorities: make everything optional, support both academic help and lighter personal connection, and design around real schedules instead of assuming extra free time.
 
---
 
## Methodology
 
**Approach:** The Connective is a Python web app where fellows create a profile with the topics they can help with and their interests. They can ask questions on The Lifeline, which suggests up to three helpers (other cohorts first), set up study groups, and post on interest boards on The Spark Board. The Huddle adds a near-live chat room for each interest category.
 
**Steps:**
1. Asked fellows what makes cross-cohort connection hard.
2. Built profiles and the help board first, then study groups.
3. Added personal connection through interest boards.
4. Added chat rooms in The Huddle.
5. Tested with pytest and by using the app, and fixed what broke.
 
**Tools and data:**
| Tool | What I used it for |
|---|---|
| Python and Streamlit | The app and its pages |
| SQLite | Saving accounts, questions, groups and posts |
| pytest | Automated tests |
| Claude | Drafting code and tests, and reviewing code |
| Grok | Planning structure and features, and drafting logins and tests |
| ChatGPT | Brainstorming interests, app names and slogans |
 
**Key decisions and trade-offs:**
| Decision | What I chose | What I didn't choose, and why |
|---|---|---|
| Connecting personally | Interest boards and near-live chat rooms | Full chat with private messages and notifications: too much to build in the time |
| Interest matching | Removed it | Keeping a list of matches: it showed names but didn't get people talking and without live chat to support conversations it didn't seem necessary|
| Study time | Optional groups | Required sessions: fellows have busy schedules which often don't align with each other, having the option to join a study group at their convenience seemed much more inclusive.|
| Board access | Boards matching your interests | Every board for everyone: I wanted each board to feel like a smaller community of people with shared interests.|
 
---
 
## Takeaways
 
- **What fellows can do now**
  - Ask for help and see suggested helpers, with other cohorts first.
  - Create and join optional study groups.
  - Post, reply and react on boards for their interests.
  - Chat with fellows in the rooms for their interests.
  - So far this is checked by automated tests and my own use. No other fellows have tried the app yet.
- **Limitations**
  - No user feedback yet, so I don't know whether it improves cross-cohort connection.
  - It has only run locally. Separate computers don't share data.
  - Passwords use a fast hash (SHA-256), so this isn't ready for real accounts.
  - Posts and chat messages have no moderation and can't be edited, deleted or reported.
  - Board posts don't appear live. Chat messages refresh every few seconds.
- **Next Steps**
  - Have a few fellows from different cohorts try it, because that tests the whole idea.
  - Use stronger password hashing, then deploy one shared copy.
  - Add a shout-outs wall to thank helpers.
 
---
 
## How to Run
 
**Requirements:** Python 3
 
```bash
git clone https://github.com/Lana-Thompson/Cohort-Connection-Application.git
cd Cohort-Connection-Application
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run src/main.py
pytest                           # run the tests
```
 
---
 
## Testing & Verification
 
| What I checked | Test | Why it matters |
|---|---|---|
| Helpers from other cohorts come first, never the asker | `test_helpers_from_other_cohorts_come_first_and_never_the_asker` | Cross-cohort help is the point |
| Two people with the same name don't share questions | `test_same_display_name_does_not_share_questions` | Names aren't unique |
| Bad study groups are rejected | `test_bad_group_is_rejected` | Nobody should join a past or incomplete group |
| Fellows in different cohorts see the same board | `test_members_from_different_cohorts_see_the_same_posts` | Boards should bridge cohorts |
 
**What isn't tested yet:** use by real fellows, screen layout, and many users at once. Details are in [`ai/validation.md`](ai/validation.md).
 
---
 
## AI Use Throughout the Project
 
**Tools and models:** Claude for code, tests and code review; Grok for planning, logins and some tests; ChatGPT for brainstorming interests, names and slogans
 
**How I worked with AI:** I used Grok to plan and draft the logins, and ChatGPT to brainstorm. With Claude, I described each feature, ran the code it drafted, and asked for changes. Full workflow: [`ai/workflow.md`](ai/workflow.md).
 
**What AI got wrong, and how I caught it:** The help board could suggest the asker as their own helper. It now matches people by account ID, and a test covers it. More in [`ai/validation.md`](ai/validation.md).
 
**What I decided myself:** the problem, which features to build or remove, and which of the AI's suggested interests, name and slogan to use.
 
---
 
## Repo Structure
 
```
Cohort-Connection-Application/
├── README.md, LICENSE, requirements.txt, pytest.ini
├── .streamlit/config.toml   # colors
├── ai/                      # how AI was used and checked
├── src/
│   ├── main.py              # sign-in, home screen, pages
│   ├── data_layer.py        # reads and writes the database
│   ├── group_boards.py      # The Spark Board
│   ├── chat.py              # The Huddle
│   ├── study_groups.py      # Study Groups
│   └── style.py             # banner and styling
└── tests/
    ├── test_chat.py          # The Huddle
    ├── test_data_layer.py    # profiles and help board
    ├── test_group_boards.py  # The Spark Board
    └── test_study_groups.py  # Study Groups
```
 
---
 
## Author
 
**Lana Thompson**
 
Built as part of The Marcy Lab School Fellowship. Licensed under the [MIT License](LICENSE).
 