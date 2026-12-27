# AI Tool and Model Comparison
 
## What I compared
 
**The task I gave both:** "We've made two features to help fellows connect academically, now we need 2 features to help them connect personally."
 
The comparison isn't perfectly equal: each tool had a different chat history, and Claude could also read my repo.
 
| Tool | What it suggested or did | What worked | What didn't |
|---|---|---|---|
| Grok (same task) | Interest matching on the Fellows List, and an "open to hang" flag with a short note | Small ideas that needed no new tables and stayed optional | Matching relied on free-text interests, so different wording would not match |
| Claude (same task) | Interest matches using a fixed list, and a weekly icebreaker board | A fixed list matches reliably, and the board works around schedules | More to build; the first interest match design didn't feel interactive, so I removed it |
 
## Other things I used them for
 
- **Grok:** drafted accounts with usernames and passwords, and tests for profiles and the help board.
- **Claude:** drafted features and tests, reviewed code and fixed bugs.
- **ChatGPT:** brainstormed interests, app names and slogans. It took several rounds of feedback to find a name I liked.
 
## Problems I saw
 
- The login code Grok gave me let an asker be suggested as their own helper and matched people by display name. Claude flagged both in review.
- Grok's tests used `add_profile`, which its login code had replaced, so the tests would not run.
- Claude misread a request and thought I wanted every board open to every fellow. I corrected it.
 
## What I chose and why
 
I used Claude for most of the building because it could work from my repo and run tests on the code. Grok helped with planning and drafted the login feature, and ChatGPT was useful for brainstorming.
 
## When I'd choose differently
 
For real student accounts, I would get the password and privacy code reviewed by a person and never paste real user data into an AI chat.
 