# Group Order — Smart Group Ordering System

## About
Group Order helps friends and classmates (2–6 people) share one order, checks that the total is at least SAR 100, and splits the delivery cost equally.

## How to use it
1. Enter the number of participants and the combined order total in SAR.
2. The system checks the limits: 2–6 participants and at least SAR 100.
3. If the total is at least SAR 100, the order is `ready`; if it falls below SAR 100 after someone leaves, it becomes `on_hold`.

## How to add a change
1. Create a new branch from `main` and make your change there.
2. Commit with a clear message and open a pull request (PR) to `main`.
3. Ask a teammate to review the PR, respond to feedback, and merge only after approval. Never merge your own PR.

## Team
| Student | Role |
|---|---|
| Rozana Al-Khuraiji | Product Owner |
| Shams Al-Tuwaijri | Software Developer |
| Refal Al-Jarallah | QA Tester |
| Lama Al-Tuwaijri | QA Engineer |

## Run the tests
Use Python 3, then run:
```bash
python test_rules.py
```
