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

### How to interpret the evidence

The dashboard ranks locations using recorded incidents and documented theft
value. Their leaders differ, which changes the first store a reviewer should
visit. Counts depend on reporting coverage. A high dollar total may reflect a
few large incidents. Sales from a single store cannot normalize a chain-wide
ranking. I would check matching time periods, store exposure and missing values
before comparing rates or allocating resources.

Run [the standalone SQL example](ranking_example.sql) with SQLite 3.25 or
newer. Five fictional rows show why the count and value rankings reverse.
A missing amount stays unknown and the report shows how many amounts were
documented. The historical notebook uses separate underlying data.

The original before-and-after sales charts cannot isolate a boycott effect.
Employee reporting frequency also reflects assignment and opportunity.
Neither measure establishes cause or individual performance.
