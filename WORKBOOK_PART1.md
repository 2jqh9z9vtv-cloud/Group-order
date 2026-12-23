# RP05 Final Project Workbook — Part 1

## Scenario selected
**B. Group Order**

## 1.1 Problem statement
People who want to place one shared order need a reliable way to check whether the group meets the ordering rules. This occurs when friends or classmates combine purchases and when a participant leaves before the order is submitted. The system enforces a group size of 2–6 people and a minimum combined order value of SAR 100. The measurable goal is to correctly accept or reject the defined boundary cases and show the correct order status.

## 1.2 Requirements
### Functional requirements
1. The system shall allow an order only when the group contains between 2 and 6 people.
2. The system shall allow an order only when the combined total is at least SAR 100.
3. The system shall change the order status to `on_hold` if the total falls below SAR 100 after a participant leaves.

### Non-functional requirements
1. The rules check shall return a result in under 1 second for a single order.
2. The system shall display delivery shares rounded to 2 decimal places.

## 1.3 User stories
1. **Given** a group has 2–6 people, **When** its total is SAR 100 or more, **Then** the system accepts the order.
2. **Given** a group has fewer than 2 people or more than 6, **When** it tries to create an order, **Then** the system rejects it.
3. **Given** an order was valid, **When** a participant leaves and the total becomes SAR 99.99, **Then** the system changes the status to `on_hold`.

## 1.4 Modules and contract
- `rules.py`: validates participant count and order total, determines order status, and splits delivery fees.
- `test_rules.py`: runs boundary and special-case tests against the rules.
- `README.md`: explains the product, usage, contribution workflow, and team roles.

### Function contract: `can_create(people, total_sar)`
- **Input:** `people` is an integer participant count; `total_sar` is a numeric combined total in SAR.
- **Output:** Boolean — `True` if people is 2–6 and total is at least 100; otherwise `False`.
- **Invalid input:** non-integer people values, Boolean values, or non-numeric totals return `False`.
