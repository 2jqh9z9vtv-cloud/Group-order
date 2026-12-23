# RP05 Final Project Workbook — Part 1

## Scenario selected
**B. Group Order**

## 1.1 Problem statement
| Part | Answer |
|---|---|
| User | Friends and classmates who place one shared order |
| Problem | The total falls under SAR 100, especially when someone leaves, and the group does not notice |
| When and where | While collecting everyone's items, before the order is sent, at school or at home |
| Evidence | _Team to add a real observation (for example, how many shared orders failed last month)_ |
| Goal (a number) | Zero orders under SAR 100 marked as ready |

**Problem statement:** Friends and classmates who place one shared order sometimes do not notice that the total has fallen under SAR 100, especially when someone leaves. This happens while they collect items, before the order is sent. Our goal is zero orders under SAR 100 marked as ready.

## 1.2 Requirements
| Type | Requirement |
|---|---|
| Functional | The system accepts an order only when the group has 2 to 6 people. |
| Functional | The system accepts an order only when the total is at least SAR 100. |
| Functional (special rule) | The system puts the order on hold if someone leaves and the total drops below SAR 100. |
| Non-functional | A rules check returns a result in under 1 second. |
| Non-functional | Each delivery share is rounded to 2 decimal places. |

## 1.3 User stories
| # | As a ... I want ... so that ... | Given | When | Then |
|---|---|---|---|---|
| 1 | As a group member, I want to create a shared order so that we can order together | 3 people and a total of SAR 120 | I create the order | The system accepts it |
| 2 | As a group member, I want the order held if the total drops so that we do not send a small order | A ready order | Someone leaves and the total becomes SAR 99.99 | The status is `on_hold` |
| 3 | As a group member, I want the size limit checked so that the group stays manageable | The group has 7 people | I try to create the order | The system says no |

## 1.4 Modules and contract
| Module | Does | Does not |
|---|---|---|
| rules.py | Checks group size and total, gives order status, splits delivery | Store orders or show messages |
| order_manager (design only) | Creates an order and updates it when someone leaves | Decide the business rules |
| notifications (design only) | Tells members the order status | Change the order |

**Contract: `order_status(total_sar)`**
- Input: order total in SAR (a number)
- Output: `"ready"` if the total is at least 100, otherwise `"on_hold"`
- If input is wrong: returns `"on_hold"`
