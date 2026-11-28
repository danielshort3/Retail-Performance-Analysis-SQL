# Retail Store Performance Analysis

This repository contains a Jupyter notebook focused on analyzing the performance of retail stores using SQL queries and visualizations. The analysis covers security incidents, theft, sales trends around a boycott, and employee reporting of empty packages.

## Quick start

Open the [retail analysis notebook](./Retail-Performance-Analysis-SQL.ipynb) on GitHub to read the SQL alongside the saved result tables and five charts. The notebook preview works without Python or database access.

For a local HTML copy, run this from the repository root in a Python environment with Jupyter nbconvert.

```sh
python -m nbconvert --to html --template basic Retail-Performance-Analysis-SQL.ipynb
```

Open `Retail-Performance-Analysis-SQL.html`. The export uses the outputs saved in the notebook. Rerunning the queries requires the original SQLite database at `data/target_packaging.db`, which is unavailable in this repository. The notebook uses Python's `sqlite3`, pandas, NumPy, Matplotlib and the included [visualization helpers](./viz_helpers.py). Its view setup drops and recreates `recent_return_divisions`.

## Table of Contents

- [Introduction](#introduction)
- [Quick start](#quick-start)
- [Queries](#queries)
- [Employee lookup](#employee-lookup)
- [Views](#views)
- [Results & Conclusions](#results--conclusions)

## Introduction

This project aims to analyze the performance of retail stores through SQL queries executed against a database. The analysis includes generating insights on security incidents, theft, sales trends, and employee reports. The project utilizes a Jupyter notebook for running queries and visualizing the results.

## Queries

### 1. Which store format has the highest average security incidents per store?

#### Objective:
To identify which store format experiences the highest average security incidents per store.

### 2. Which states have the highest average recorded daily theft?

#### Objective:
To determine which states have the highest average recorded daily theft.

### 3. Has the recent boycott actually affected our store?

#### Objective:
To compare recorded sales before and after the boycott started. The comparison describes sales trends and cannot isolate the effect of the boycott.

### 4. Which employees have reported the most empty packages in the current month?

#### Objective:
To identify the employees who have reported the most empty packages in the current month.

## Employee lookup

The notebook's **Stored Procedures** section implements a Python helper, `get_employee_details`, that binds an employee ID to a SQLite query.

## Views

### Create a view to pull recent return divisions

#### Objective:
To provide an easy way to see the categories of items that are most frequently returned, aiding in quality control and inventory management.

## Results & Conclusions

The inventory-loss and theft-reporting measures on my portfolio describe outcomes from my workplace. [Retail portfolio case study](https://www.danielshort.me/portfolio/retailStore)

### Key Findings:
- **Security Incidents Across Store Formats:** StoreFormat_47 exhibited the highest average security incidents per store.
- **States with Highest Theft:** The states with the most alarming rates of average recorded daily theft are State_38, State_03, and State_20.
- **Sales Around the Boycott:** Sales have been in decline year-over-year, with a sharp decline in 2023.
- **Employee Reporting of Empty Packages:** Employees 231, 098, and 196 have reported the highest number of empty packages for the current month.

### Recommendations:
- **Allocate More Security Resources:** Given the high rate of security incidents at StoreFormat_47 locations.
- **Targeted Loss Prevention:** Focus more on States 38, 03, and 20 for loss prevention initiatives.
- **Investigate the Impact of Boycotts:** Conduct a thorough analysis of customer sentiment and public relations effectiveness.
- **Investigate Employee Reports:** Recognize the vigilance of high-reporting employees and understand whether their sections are more prone to theft or loss.
