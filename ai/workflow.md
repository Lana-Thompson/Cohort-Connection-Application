# AI Workflow
 
How I used AI to build The Connective.
 
## My workflow
 
```mermaid
flowchart LR
    A[Define: talk to fellows, write the problem] --> B[Plan: choose features with AI help]
    B --> C[Prompt: ask for one feature at a time]
    C --> D[Run it and try it]
    D --> E{Does it do what I want?}
    E -->|No| C
    E -->|Yes| F[Commit and push]
```
 
## Steps
 
| Step | What I did | What the AI did | How it was checked |
|---|---|---|---|
| 1. Define the problem | Talked to fellows and added my own experience | Claude suggested a problem statement from my notes | Compared it with what fellows said |
| 2. Plan | Chose what to build | Grok and Claude suggested structure and features; ChatGPT brainstormed interests and names | I picked, changed or cut ideas |
| 3. Build in small steps | Asked for one feature or change at a time | Claude drafted most of the code; Grok drafted the logins | I added it to my repo and ran the app |
| 4. Test | Tried features in the app | Claude and Grok wrote pytest tests; Claude ran them | Ran `pytest` and used the app |
| 5. Fix problems | Reported errors and odd behavior | Claude suggested causes and fixes | Ran the app again |
| 6. Revise | Removed, renamed and redesigned features | Claude updated the code | Checked that it matched what I asked for |
 
## Context I gave the AI
 
- The project brief and the interview repo template
- My notes from conversations with fellows
- My GitHub repo, so changes fit the current code
- My cohort names, help topics and interest categories
- Error messages and database output when something broke
 
## Prompt examples
 
**Prompt 1:** "I want a fellow to be able to select a time, a date, a location and a topic and I want all study groups to live on a separate page."
**What happened:** Claude built a Study Groups page. After I added logins, I asked it to adjust the feature to fit my new code.
 
**Prompt 2:** "ehh it still feels disconnected i want it to be more interactive"
**What happened:** Claude suggested replies and reactions. I chose both and asked for a refresh button and a Jamboard-style look.
 
**Prompt 3 (where the AI got it wrong):** "i want the spark board to be shared across all cohorts so everyone sees the same boards"
**What happened:** Claude first took this to mean every fellow should see every board. I corrected it: boards are shared across cohorts, but fellows only see boards for their interests.
 
## Where I stayed in charge
 
- I chose the problem and talked to fellows about it.
- I removed interest matching because it showed names but didn't get people talking.
- I kept each Spark Board limited to fellows with that interest.
- I added live chat even though it was first left out.
- I cut ChatGPT's interest list down to what I wanted.
- I rejected many name ideas before choosing The Connective and the slogan "Connecting beyond the familiar" from its suggestions.
 