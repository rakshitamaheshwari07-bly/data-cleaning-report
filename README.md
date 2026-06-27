# Data Cleaning & Reporting Automation

Internship Task 4 — Thiranex Data Analytics Internship

## Overview
This project automates the cleaning of a messy sales dataset and generates 
visual reports using Python and Power BI.

## Problem
The raw dataset (`raw_sales_data.csv`) contained common real-world data 
quality issues:
- Missing values (Customer, Region, Product, Quantity, Price, Amount)
- Duplicate rows
- Inconsistent text casing/spacing (e.g. "NORTH", "north ", "East")
- Mixed date formats within the same column (e.g. `2026-04-15`, `03/19/2026`, `18-05-2026`)

## Approach

### 1. Data Cleaning (Python / pandas)
- Removed duplicate rows
- Standardized text fields (`Region`, `Product`) using `.str.strip()` and `.str.title()`
- Parsed mixed-format dates using `pd.to_datetime(..., format='mixed')`
- Handled missing values column-wise:
  - Categorical fields → filled with `'Unknown'`
  - `Quantity` → filled with median
  - `Price` → filled with median price per product
  - `Amount` → recalculated as `Quantity * Price`

### 2. Automated Reporting (Python)
- Generated region-wise sales summary
- Created a bar chart (`sales_by_region.png`) using matplotlib

### 3. Visual Dashboard (Power BI)
Built using the cleaned dataset (`clean_sales_data.csv`):
- KPI Cards: Total Sales, Total Orders
- Bar chart: Sales by Region
- Line chart: Sales Trend by Month

## Files
| File | Description |
|---|---|
| `raw_sales_data.csv` | Original messy dataset |
| `clean_data.py` | Cleaning + reporting script |
| `clean_sales_data.csv` | Cleaned output dataset |
| `sales_by_region.png` | Auto-generated chart |
| `data_cleaning dashboard.pbix` | Power BI dashboard |

## Outcome
Gained hands-on understanding of data preprocessing, automation logic, 
and reporting/visualization workflows using Python and Power BI.