# Problem Definition and Use Cases

## 1. Project Title
Savings Goal Planner – A Conversational AI-Based Savings Planning Assistant

## 2. Domain
Finance – Personal Savings and Financial Goal Planning

## 3. Real-World Problem
Individuals often set financial savings goals, such as purchasing a laptop, funding education, planning a vacation, or building an   
emergency fund. However, they may not know how much money they need to save regularly to achieve a particular target within a specified period.  

Traditional savings calculators require users to manually enter values and recalculate whenever their target, existing savings, or deadline changes.
They also provide limited conversational support for users who want to modify their plans through natural-language instructions.  

The Savings Goal Planner addresses this problem through a conversational interface. It collects three primary inputs:  
1. Target savings amount.  
2. Current savings amount.  
3. Time available to achieve the target.

Based on these inputs, the application calculates the remaining amount and the required monthly savings contribution. Users can revise their inputs through conversation,
and the application recalculates the plan and updates the dashboard.  
The application uses the following calculation:
1. Remaining Savings
2. Remaining Savings = Target Amount − Current Savings
3. Monthly Savings Contribution = Remaining Savings / Number of Months

If current savings are equal to or greater than the target, the application reports that the goal has been achieved and sets the remaining contribution to zero.

## 4. Target Users
The intended users are:  
**1.Students:** Individuals planning savings for laptops, educational expenses, courses, or other academic needs.  
**2.Young professionals:** Individuals planning for purchases, travel, or personal financial goals.  
**3.First-time savers:** Individuals who need a simple way to understand how much they should save regularly.  
**4.Individuals with changing financial goals:** Users who need to revise their savings target, current savings, or deadline.  

The application is designed for individual savings planning and does not require access to actual bank accounts or financial records.

## 5. Expected Benefits

| Benefit | Expected outcome |
| --- | --- |
| Conversational interaction | Users can update savings details using natural-language messages. |
| Monthly contribution calculation | Users can identify the regular contribution needed to reach their target. |
| Dynamic recalculation | Changes to target, current savings, or timeline update the savings plan. |
| Progress tracking | Users can see the amount saved and percentage of the goal achieved. |
| Centralized plan summary | The dashboard and sidebar display the latest savings information. |
| Input validation | Invalid or incomplete values are identified and clarified. |

## 6. Project Boundaries and Scope
### 6.1 In Scope

The Phase I implementation includes:  
1. Collecting the target savings amount. 
2. Collecting the user's current savings.  
3. Collecting the number of months available to reach the goal.  
4. Calculating the remaining savings amount.  
5. Calculating the required monthly contribution. 
6. Maintaining conversation context across multiple turns.  
7. Identifying which savings parameter the user wants to change.  
8. Recalculating the plan after a user correction or update.  
9. Displaying savings progress as a percentage.  
10. Showing updated values in the Streamlit dashboard and sidebar.  
11. Handling missing, invalid, and ambiguous input through clarification messages.

### 6.2 Out of Scope
The Phase I implementation does not include:
1. Connecting to real bank accounts or payment systems.  
2. Automatically transferring money or creating standing instructions.  
3. Predicting investment returns or stock market performance.  
4. Calculating compound interest or inflation-adjusted returns.  
5. Providing investment recommendations or financial advice.  
6. Verifying a user's actual bank balance.  
7. Sending automatic reminders or notifications.  
8. Managing multiple users or shared savings accounts.  
9. The monthly contribution calculation assumes equal contributions throughout the selected period and does not include interest or investment returns.

## 7. Measurable Objectives
The following objectives define the expected acceptance criteria for Savings Goal Planner.
| ID | Objective | Measurement / Success Criteria |
| --- | --- | --- |
| O1 | Collect the three essential savings inputs. | Target, current savings, and timeline are stored correctly. |
| O2 | Calculate the monthly contribution. | Calculated value matches the expected formula for valid inputs. |
| O3 | Maintain conversation context. | Previously supplied values remain available during subsequent turns. |
| O4 | Support conversational updates. | At least five distinct conversational scenarios execute successfully. |
| O5 | Recalculate after modifications. | Dashboard values reflect the latest user-provided values after each update. |
| O6 | Track savings progress. | Progress percentage is correctly calculated and capped at 100%. |
| O7 | Handle invalid or incomplete input. | Invalid values are rejected and missing details trigger clarification. |

## 8. Functional Requirements
| Requirement ID | Functional Requirement |
| --- | --- |
| FR01 | The system shall accept a savings target amount from the user. |
| FR02 | The system shall accept the user's current savings amount. |
| FR03 | The system shall accept the number of months available to achieve the target. |
| FR04 | The system shall calculate the remaining savings amount. |
| FR05 | The system shall calculate the required monthly savings contribution. |
| FR06 | The system shall maintain the target, current savings, and timeline across conversational turns. |
| FR07 | The system shall identify whether a user message changes the target, current savings, or timeline. |
| FR08 | The system shall update the relevant parameter without unintentionally changing other parameters. |
| FR09 | The system shall recalculate the monthly contribution after an input change. |
| FR10 | The system shall display the latest savings values in the dashboard and sidebar. |
| FR11 | The system shall calculate and display savings progress. |
| FR12 | The system shall validate numerical inputs and reject invalid values. |
| FR13 | The system shall request clarification when a required value is missing or ambiguous. |
| FR14 | The system shall inform the user when the savings goal has been achieved. |



## 9. Conversational Use Cases
The following scenarios represent distinct user interactions supported by the Savings Goal Planner. The amounts are illustrative test inputs.  
### UC01 – Create a New Savings Plan  
**Objective:** Create a savings plan using the target amount, current savings, and deadline.  

**Example user input:**  
"My savings target is ₹1,00,000. I have already saved ₹20,000, and I want to achieve this in 8 months."  

**Expected behavior:**  
Identify the target amount as ₹1,00,000.  
Identify current savings as ₹20,000.  
Identify the timeline as 8 months.  
Store all three values in the dialogue state.  
Calculate the remaining amount and monthly contribution.  
Display the updated plan.  

**Expected output:**  
Target: ₹1,00,000  
Current savings: ₹20,000  
Remaining amount: ₹80,000  
Timeline: 8 months  
Monthly contribution: ₹10,000  
Progress: 20%  

**Success criteria:** All three inputs are correctly extracted and stored, and the monthly contribution is calculated as ₹10,000.

### UC02 – Update the Savings Target
**Objective:** Modify the target amount without changing existing savings or timeline.

**Initial dialogue state:**  
Target: ₹1,00,000  
Current savings: ₹20,000  
Timeline: 8 months  

**Example user input:**  
"Change my savings target to ₹1,20,000."

**Expected behavior:**  
Recognize the message as a target update.  
Change the target to ₹1,20,000.  
Retain current savings of ₹20,000.  
Retain the timeline of 8 months.  
Recalculate the remaining amount and monthly contribution.  

**Expected output:**  
Target: ₹1,20,000  
Current savings: ₹20,000  
Remaining amount: ₹1,00,000  
Timeline: 8 months  
Monthly contribution: ₹12,500  
Progress: 16.67%  

**Success criteria:** Only the target amount changes, and all dependent calculations and dashboard values reflect the new target.

### UC03 – Update Current Savings
**Objective:** Update the existing savings amount when the user reports a new balance.

**Initial dialogue state:**  
Target: ₹1,00,000  
Current savings: ₹20,000  
Timeline: 8 months  

**Example user input:**
"I have now saved ₹40,000."  

**Expected behavior:**  
Recognize the message as an update to current savings.  
Replace the previous current savings value with ₹40,000.  
Retain the target and timeline.  
Recalculate the remaining amount, monthly contribution, and progress.  

**Expected output:**
Target: ₹1,00,000  
Current savings: ₹40,000  
Remaining amount: ₹60,000  
Timeline: 8 months  
Monthly contribution: ₹7,500  
Progress: 40%  

**Success criteria:** Current savings are updated to ₹40,000, while the other two inputs remain unchanged.

### UC04 – Revise the Savings Timeline
**Objective:** Change the deadline and recalculate the required contribution.

**Initial dialogue state:**  
Target: ₹1,00,000  
Current savings: ₹20,000  
Timeline: 8 months  

**Example user input:**  
"I want to achieve my goal in 10 months instead."

**Expected behavior:**  
Identify the requested timeline change.  
Update the timeline from 8 to 10 months.  
Retain the target and current savings.  
Recalculate the monthly contribution.  

**Expected output:**  
Target: ₹1,00,000  
Current savings: ₹20,000  
Remaining amount: ₹80,000  
Timeline: 10 months  
Monthly contribution: ₹8,000  
Progress: 20%  

**Success criteria:** The timeline changes to 10 months and the monthly contribution is recalculated as ₹8,000.

### UC05 – Handle Missing Information
**Objective:** Ask the user for missing information instead of calculating an incomplete plan.

**Example user input:**  
"I want to save ₹1,50,000."  

**Expected behavior:** 
Recognize the target amount.  
Store the target amount.  
Check whether current savings and timeline are available in the dialogue state.  
If those values are unavailable, ask the user to provide them.  
Avoid presenting a final monthly contribution until the required information is available.  

**Expected output:**  
"Your target amount is ₹1,50,000. To calculate your monthly savings contribution, please tell me how much you have already saved and how many months you have to reach your goal."

**Success criteria:** The system identifies the missing inputs, asks for clarification, and does not produce a misleading contribution calculation.

### UC06 – Handle Invalid Input
**Objective:** Prevent invalid values from corrupting the savings plan.

**Example user input:**  
"I want to achieve my savings goal in 0 months."

**Expected behavior:**  
Recognize the attempted timeline update.    
Validate that the number of months must be greater than zero.   
Reject the invalid value.  
Retain the previously valid timeline.  
Ask the user to provide a valid timeline.  

**Expected output:**  
"Your timeline must be at least 1 month. Please provide a valid number of months. Your existing savings plan has not been changed."

**Success criteria:** The invalid timeline is rejected, existing dialogue state remains unchanged, and a clear correction message is displayed.

### UC07 – Goal Already Achieved
**Objective:** Identify when current savings meet or exceed the target.

**Example user input:**
"My target is ₹2,00,000 and I have already saved ₹2,00,000."

**Expected behavior:**  
Update the target and current savings.  
Calculate the remaining amount as zero.  
Set the required monthly contribution to zero.  
Display progress as 100%.  
Inform the user that the goal has been achieved.  

**Expected output:**
Target: ₹2,00,000
Current savings: ₹2,00,000
Remaining amount: ₹0
Monthly contribution: ₹0
Progress: 100%
Status: Goal achieved!

**Success criteria:** The application correctly identifies goal completion without attempting to calculate a positive monthly contribution.
