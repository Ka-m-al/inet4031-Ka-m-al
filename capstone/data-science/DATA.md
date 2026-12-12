
# Data Design — Harborlight Logistics

## Purpose
The purpose of this project is to analyze fictional support tickets for Harborlight Logistics and help determine whether the support desk needs additional employees.

## Dataset
I generated 12,000 synthetic support tickets covering 120 days, starting July 1, 2026. The data was created using Python and saved to data/generated.csv.

## Ticket Categories
The tickets were divided into five categories:
- Network
- Login and Access
- Printers and Labels
- Scanners
- Dispatch Application

## Resolution Times
Closed tickets were assigned resolution times using a lognormal distribution. Most tickets were resolved relatively quickly, while some took longer. Open tickets did not have resolution times.

## Assumptions
About 85% of tickets were randomly marked as closed. Ticket dates and categories were generated randomly using a fixed seed so the dataset can be reproduced.

## Limitations
All tickets are fictional. The dates, categories, and resolution times were generated for this assignment and do not represent actual company operations. The dataset does not include agent handling time, so staffing calculations require additional assumptions.

