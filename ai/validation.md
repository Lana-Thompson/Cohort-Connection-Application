# AI Validation

> **DELETE THIS BOX:** How you proved the AI's work was right. Interviewers ask "What did the AI get wrong, and how did you catch it?" and "How do you know it works?" This page answers both.
>
> There are two kinds of checks. You need **both**:
> - **Deterministic tests:** code that runs the same way every time and gives a clear pass or fail (a `pytest` test, a data check). Anyone can rerun them with `pytest`. Use these for anything that could break again: functions, calculations, data cleaning, edge cases.
> - **Inspection:** checks you did by reading or comparing by hand (reading every line of a function, comparing output to the raw file, trying the app as a user). Use these when a test is hard to write, and say exactly what you compared.
>
> **AI can help write your tests, but you must understand each one.** For every test, you should be able to say what it checks, why that matters, and what would make it fail. A good habit: break the code on purpose and confirm the test fails.
>
> **Ideas by track**
> - **SWE:** normal input, empty input, bad input, duplicates, very large input, an API that's down, a missing file.
> - **DA:** row counts before and after cleaning, no unexpected missing values, values in a valid range, no duplicate IDs, totals that match the source, one calculation checked by hand, a chart that matches the table behind it.

## What the AI got wrong
 
| What the AI produced | What was wrong or risky | How it was caught | What changed |
|---|---|---|---|
| A help request board | Fellows could be suggested as the helper for their own question | I was testing the application and noticed this error | The asker is left out, using their account ID |
| Question matching by display name | Two fellows with the same name would see each other's suggested questions | Claude flagged it while reviewing my code | Questions are matched by account ID |
| Login code that replaced `add_profile()` | The old tests still used it, so they would not run | I was running the test and saw the error as some of the tests were failing| The tests now register accounts |
| A change to open every board to every fellow | It was not what I meant and wouldnt promote | I read the reply to my prompt and corrected it | Boards stay limited to fellows with that interest |
 
## Deterministic tests
 
| Test (file::name) | Who wrote it | In my words: what it checks and why | Did it ever fail? |
|---|---|---|---|
| `tests/test_data_layer.py::test_saved_profile_can_be_read_back` | AI draft, I edited | Checks that a new profile is saved with the right information | Yes, before I added the topics as a list instead of two separate strings |
| `tests/test_data_layer.py::test_missing_information_is_rejected` | AI draft, I edited | A profile with missing information raises a `ValueError` and is not saved, since incomplete profiles could break other parts of the app | Yes, before I checked for the `ValueError` |
| `tests/test_data_layer.py::test_helpers_from_other_cohorts_come_first_and_never_the_asker` | AI | Other cohorts are suggested first and you are never your own helper | No |
| `tests/test_study_groups.py::test_bad_group_is_rejected` | AI | A study group with a past date or no location is rejected | No |
| `tests/test_study_groups.py::test_finished_groups_are_hidden` | AI draft, I edited | Past groups are hidden so nobody joins one that is over | No |
| `tests/test_group_boards.py::test_cannot_post_on_a_board_you_did_not_join` | AI | Only fellows with a matching interest can post on a board | No |
| `tests/test_chat.py::test_cannot_message_a_room_you_did_not_join` | AI | Only fellows with a matching interest can send to a chat room | No |
| `tests/test_accounts_and_answers.py::test_bad_sign_in_is_refused` | AI | A wrong password or unknown username cannot log in | Yes, when the password check was switched off on purpose |
| `tests/test_accounts_and_answers.py::test_blank_answer_leaves_the_question_open` | AI | An empty answer does not mark a question solved | No |
 
**How to run them:** `pytest` from the repo root.
 
## Inspection checks
 
| What I inspected | What I compared it to | What I found |
|---|---|---|
| Functions the AI wrote | My one-page spec and my prompts | The AI often added features I had not asked for, so I told it to remove them |
| Spark Board posts in the database | What showed on screen for another account | The post was saved; the other account needed to be on the matching board |
 
## What I haven't verified yet
 
- No other fellows have tried the app.
- I haven't checked that data is shared between separate computers. Each running copy has its own database.
- Chat and boards have no moderation.
- I haven't tested many users at once.
 