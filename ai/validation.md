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

> **DELETE THIS BOX:** List real mistakes, even small ones. This is one of the strongest things you can show an interviewer.

| What the AI produced | What was wrong or risky | How I caught it | What I changed |
|---|---|---|---|
| Functions to allow students to use a help request board| Fellows were able to be suggested their own questions as a helper | I was running the code and testing out how it worked | The questions are identified by using the fellows unique id numbers instead of display name. |

## Deterministic tests

> **DELETE THIS BOX:** One row per important test. "In my words" is required, even if AI drafted the test.

| Test (file::name) | Who wrote it | In my words: what it checks and why | Did it ever fail? |
|---|---|---|---|
| `tests/test_data_layer.py::test_saved_profile_can_be_read_back` | AI draft, I edited | This test checks that the add_profile() and list_profile() functions work correctly and that the information in each profile created is saved appropriately | Yes, the test was failing before I added the topics as a list of topics instead of two individual strings |
| `tests/test_data_layer.py::test_missing_information_is_rejected` | Ai drafted, I edited | This test checks that if theres any missing information in the profile creation that the add profile function raises a value error and the profiles aren't added to the list of profiles. PRofile with missing information would raise errors in other parts of the program | The test was failing before I checked for the value error |
| `tests/test_study_groups.py::test_bad_group_is_rejected` | Ai | This test checks that a study group with missing values or bad values raises a value error. This is important because having a faulty study group can cause errors in the code| The test was created correctly from the start and never failed. |
| `tests/test_study_groups.py::test_finished_groups_are_hidden` | Ai drafted, I edited | This test checks that once a study group has passed, is hidden, which is important because we don't want fellows to be able to join study groups from the past.  | The test was created correctly from the start and never failed. |

**How to run them:** `pytest` from the repo root.

## Inspection checks

| What I inspected | What I compared it to | What I found |
|---|---|---|
| Every function the AI wrote | My one page spec and the prompts given to AI | Often times the ai would add an additional feature that i didn't include in the prompt so i would redirect it to fix its code without the additional feature|
| [e.g., Summary totals] | [The raw CSV, filtered by hand in a spreadsheet] | [e.g., Matched for 3 sample days] |

## What I haven't verified yet

[Be honest. e.g., "I haven't tested with more than 100 rows, so I don't know how it performs at full size. I'd test that next."]
