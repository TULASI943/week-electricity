# Weekly Electricity Consumption Matrix

## Student Details
- **Name:** Your Name
- **Roll Number:** N26V01A0395
- **Branch:** CSE
- **Section:** 5

## 1. Problem Statement
To process appliance-wise electricity consumption readings across seven days, calculate daily and appliance-wise total consumption, and identify electricity consumption exceeding specified limits.

## 2. Objectives
- To store electricity readings using a 2D list.
- To calculate daily electricity consumption.
- To calculate appliance-wise weekly consumption.
- To calculate total weekly electricity usage.
- To identify consumption exceeding specified limits.

## 3. Assumptions
- Electricity consumption is measured in units.
- Four appliances are considered.
- Readings are collected for seven days.
- Daily consumption limit is 15 units.
- Weekly appliance consumption limit is 30 units.
- All readings are non-negative numbers.

## 4. Algorithm
1. Start the program.
2. Initialize appliance names and days of the week.
3. Store electricity consumption readings in a 2D list.
4. Display the consumption matrix.
5. Calculate and display appliance-wise weekly totals.
6. Calculate and display daily electricity totals.
7. Compare daily totals with the daily limit.
8. Calculate total weekly electricity consumption.
9. Compare appliance-wise totals with the weekly limit.
10. Display warnings if limits are exceeded.
11. Stop the program.

## 5. Pseudocode

```text
START
    Initialize appliances and days
    Store consumption matrix

    FOR each appliance
        Calculate weekly total
        Display appliance total
    END FOR

    FOR each day
        Calculate daily total
        Display daily total

        IF daily total > daily limit
            Display warning
        END IF
    END FOR

    Calculate weekly total
    Display weekly total

    FOR each appliance
        IF appliance total > weekly limit
            Display appliance warning
        END IF
    END FOR
STOP
```

## 6. Python Concepts Used
- Variables
- Lists
- Two-dimensional lists
- For loops
- Nested loops
- If-else conditions
- Built-in `sum()` function
- Arithmetic operators
- Print statements

## 7. Test Cases

| Test Case | Input / Condition | Expected Result |
|---|---|---|
| 1 | Normal readings | Display daily and weekly totals |
| 2 | Daily total above 15 | Display daily warning |
| 3 | Appliance total above 30 | Display appliance warning |
| 4 | All readings within limits | No warnings |
| 5 | Different readings for seven days | Calculate updated totals |

## 8. Expected Output

```text
WEEKLY ELECTRICITY CONSUMPTION MATRIX

Appliance-wise Consumption:
Fan : [2, 2, 3, 2, 2, 3, 2]
Light : [1, 1, 1, 1, 1, 2, 1]
AC : [5, 6, 5, 7, 6, 8, 5]
Refrigerator : [3, 3, 3, 3, 3, 3, 3]

Appliance-wise Total Consumption:
Fan : 16 units
Light : 8 units
AC : 42 units
Refrigerator : 21 units

Daily Total Consumption:
Monday : 11 units
Tuesday : 12 units
Wednesday : 12 units
Thursday : 13 units
Friday : 12 units
Saturday : 16 units
Warning: Consumption exceeds daily limit!
Sunday : 11 units

Total Weekly Electricity Consumption: 87 units

Appliances exceeding weekly limit:
AC exceeds the limit with 42 units

Program completed successfully.
```

## 9. Conclusion
This program successfully calculates daily, appliance-wise, and total weekly electricity consumption using Python. It also identifies appliances and days that exceed the specified electricity consumption limits.
