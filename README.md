# E-Commerce-Funnel-Unit-Economics-SQL-Analytics-Engine
This project provides a comprehensive end-to-end data pipeline and SQL analytics engine designed to analyze user behavior, conversion funnels, and unit economics for an e-commerce platform.
# 🛒 E-Commerce Funnel & Unit Economics SQL Analytics Engine

## 📌 Project Overview
This project provides an end-to-end data processing pipeline and SQL analytics engine designed to analyze user behavior, conversion funnels, and unit economics for an e-commerce platform.

Using a real-world dataset of **9,380+ raw event logs** (`user_events.csv`), the engine tracks user progression across 5 sequential checkout stages (`page_view` → `add_to_cart` → `checkout_start` → `payment_info` → `purchase`). It evaluates acquisition channel efficiency and calculates essential commercial metrics, including Average Order Value (**AOV**) and Revenue per Visitor (**RPV**).

---

## 🛠️ Tech Stack & Prerequisites
* **Language:** Python 3.x
* **Database:** MySQL / MariaDB (via XAMPP & phpMyAdmin)
* **Libraries:** `pandas`, `pymysql`
* **Development Environment:** PyCharm / VS Code

---

## 📁 Project Structure
```text
├── user_events.csv       # Raw input event log dataset (9,380+ records)
├── load_csv_data.py      # Python script to clean & import CSV data into MySQL
├── queries.sql           # Production-ready SQL analytical queries
└── README.md             # Project documentation
