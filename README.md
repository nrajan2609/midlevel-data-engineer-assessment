## Overview
This project implements a complete data engineering solution that processes sales and customer data.  
It covers:
- Python ETL pipeline (JSON to relational DB)
- SQL schema + queries
- SSIS pipeline (customer_data.json to SQL table)
- Power BI dashboard (sales + customers)

## ETL Approach
- Extracted JSON using Python (pandas).
- Cleaned invalid dates, negative quantities, nulls.
- Implemented incremental load logic (only new transactions).
- Loaded into DuckDB/Postgres.

## Database Schema
- Customers(customer_id PK, name, email, region, join_date, loyalty_points)
- Products(product_id PK, name, category, price)
- Transactions(transaction_id, customer_id, product_id, quantity, discount, date, region)

## SSIS Package
- Source: customer_data.json
- Derived Column: normalize dates, validate emails
- Conditional Split: route invalid rows to ErrorLog
- Destinations: SQL Customers table + ErrorLog
- Parameters: SourcePath, DestConnection

## Power BI Dashboard
Visuals:
- Bar Chart: Total Sales by Region
- Line Chart: Monthly Sales Trend
- Table: Top 5 Products by Revenue
- Card: Total Customers and Avg Sales per Transaction
- Donut Chart: Loyalty Points Distribution

DAX Measures:
- Total Sales 
- Avg Sale per Transaction 
- Total Loyalty Points 
- High-Value Transactions 
- Sales YTD 

This section demonstrates how the dashboard connects sales performance with customer loyalty, identifies regional strengths and highlights product revenues.

## Challenges & Solutions
- Invalid dates - handled with Derived Column and default values.
- Null/invalid emails - redirected to ErrorLog.
- Very long names/emails - increased column widths in SSIS.
- Mixed date formats - standardized it.
- Schema mismatches - adjusted SQL data types.
- Power BI relationships not auto detected - created manually.
- Deployment portability - solved with Project Parameters in SSIS.

## Production Deployment Suggestions
- Use parameterized paths for environment portability.
- Schedule ETL pipelines with SQL Server Agent.
- Add logging and monitoring for error handling.
- Store data in a centralized data warehouse.
- Implement incremental loads to reduce processing time.
- Secure sensitive data (emails, loyalty points).