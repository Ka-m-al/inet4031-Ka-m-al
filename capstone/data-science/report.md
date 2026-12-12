# Harborlight Logistics: Support Desk Analysis

## Business Problem

Harborlight Logistics currently has six support desk employees. The purpose of this project was to analyze support tickets and determine whether the company may need additional staff. I examined ticket volume, resolution times, and the most common issues to make a staffing recommendation.

## Data Overview

I generated 12,000 fictional support tickets covering July 1 through October 28, 2026. The data included five categories: Network, Login and Access, Dispatch Application, Scanners, and Printers and Labels. All tickets had categories, and closed tickets had resolution times. The dataset was synthetic, meaning it was created for this project rather than collected from real customers.

## Key Findings

**1. Weekly Ticket Volume**

Weekly ticket volume was generally stable. The statistical analysis showed a slope of -0.391 tickets per week with a p-value of 0.77206. Since the p-value was greater than 0.05, there was no statistically significant evidence of an increasing or decreasing trend.

**2. Resolution Times**

The median resolution times were fairly similar across the five categories, ranging from 3.31 to 3.41 hours. Network tickets had the highest 90th percentile resolution time at 9.86 hours, meaning some network issues took substantially longer to resolve than a typical ticket.

**3. Busiest Categories**

Login and Access had the most tickets with 2,463, followed by Network with 2,413 and Dispatch Application with 2,392. However, the differences between categories were relatively small. This suggests that support coverage should be spread across multiple issue types rather than focused entirely on one category.

## Staffing Calculation

The dataset contains approximately 100 tickets per calendar day. Assuming tickets arrive during an 11-hour support window, this equals about 9.09 tickets per hour.

For this estimate, I assumed each ticket requires 30 minutes of active employee work and that employees spend 75% of their working time handling tickets.

Agents needed = (9.09 × 0.5) ÷ 0.75 = 6.06

Rounding up gives approximately **7 employees**.

If ticket volume increases by 20%, the estimated arrival rate becomes 10.91 tickets per hour.

Agents needed = (10.91 × 0.5) ÷ 0.75 = 7.27

Rounding up gives approximately **8 employees**.

## Limitations

The dataset was randomly generated, so the findings do not represent actual customer activity. Ticket resolution time also does not equal active employee handling time. The staffing calculations depend on assumed handling time, employee utilization, and operating hours. Actual staffing decisions would require real ticket arrival patterns, handling times, schedules, and service expectations.

## Final Recommendation

Based on the synthetic data and the stated assumptions, I recommend increasing the support desk from six to seven employees, with the option of adding an eighth employee if ticket volume increases by 20%. Coverage should focus on the assumed 8 AM–7 PM support window, with employees trained to handle Login and Access, Network, and Dispatch Application issues. Before making a real hiring decision, the company should verify these estimates using actual support desk data.