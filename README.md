# DataOps CI/CD Learning Project

## Overview

This repository is a **learning-focused DataOps project** designed to demonstrate how modern DevOps practices can be applied to data engineering workflows.

It is intentionally simplified and **not intended for production use**. Instead, it provides a hands-on way to understand how to build, test, and automate data pipelines in a structured and reproducible manner.

---

## Learning Objectives

By working through this project, you will gain practical experience in:

* Building a basic **Python-based ETL pipeline**
* Cleaning and transforming raw datasets
* Implementing **data quality tests**
* Automating workflows using **GitHub Actions (CI/CD)**
* Containerizing applications with **Docker**
* Managing infrastructure using **Terraform (IaC)**

---

## Why This Project Matters

In real-world data engineering, pipelines must be:

* Easy to execute
* Reliable and testable
* Safe to modify and deploy

**DataOps** brings software engineering best practices into data workflows, enabling teams to detect issues early and deliver high-quality data consistently.

This project focuses on core concepts in a simplified environment:

* **ETL** – Extract, transform, and load data
* **Testing** – Validate data integrity
* **CI/CD** – Automate testing and deployment workflows
* **Docker** – Ensure environment consistency
* **Terraform** – Define infrastructure as code

---

## Project Structure

```
dataops-ci-cd-assignment/
│-- .github/
│   └── workflows/
│       └── ci.yml
│-- data/
│   ├── raw/
│   │   └── customers.csv
│   └── processed/
│-- src/
│   └── etl.py
│-- terraform/
│   └── main.tf
│-- tests/
│   └── test_etl.py
│-- Dockerfile
│-- requirements.txt
└── README.md
```

---

## Component Overview

| Path/File                  | Description                             |
| -------------------------- | --------------------------------------- |
| `data/raw/customers.csv`   | Source dataset used in the pipeline     |
| `data/processed/`          | Stores cleaned output data              |
| `src/etl.py`               | ETL script for processing data          |
| `tests/test_etl.py`        | Validates data quality (no null values) |
| `.github/workflows/ci.yml` | CI pipeline for automation              |
| `Dockerfile`               | Defines containerized execution         |
| `terraform/main.tf`        | Example Infrastructure as Code          |
| `requirements.txt`         | Python dependencies                     |

---

## ETL Pipeline Workflow

The pipeline (`src/etl.py`) follows three key stages:

### 1. Extract

Reads raw data from:

```
data/raw/customers.csv
```

### 2. Transform

* Removes rows containing missing values
* Prepares the dataset for downstream use

### 3. Load

Writes cleaned data to:

```
data/processed/cleaned_customer.csv
```

This simple pipeline demonstrates an important DataOps principle:
**pipelines should be modular, repeatable, and testable.**

---

## Setup Guide

### 1. Initialize Project

```bash
mkdir dataops-ci-cd-assignment
cd dataops-ci-cd-assignment
git init
```

Create directories:

```bash
mkdir -p data/raw data/processed src tests terraform .github/workflows
```

---

### 2. Create Virtual Environment

**Windows (PowerShell):**

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Pipeline

```bash
python src/etl.py
```

Expected output:

```
ETL process completed successfully.
```

Check output file:

```
data/processed/cleaned_customer.csv
```

---

## Running Tests

Run ETL first:

```bash
python src/etl.py
```

Then execute tests:

```bash
pytest
```

### What the Test Does

* Ensures the processed dataset contains **no null values**

### Why Testing Matters

* Prevents pipeline failures
* Provides quick feedback on changes
* Ensures data reliability before merging code

---

## CI/CD with GitHub Actions

Workflow file:

```
.github/workflows/ci.yml
```

### Pipeline Steps

* Checkout repository
* Set up Python environment
* Install dependencies
* Execute ETL pipeline
* Run tests

This ensures that all changes are automatically validated before integration.

---

## Docker Usage

### Build Image

```bash
docker build -t dataops-etl .
```

### Run Container

```bash
docker run dataops-etl
```

Docker ensures the pipeline runs consistently across different environments.

---

## Terraform (Infrastructure as Code)

Navigate to Terraform directory:

```bash
cd terraform
```

### Initialize

```bash
terraform init
```

### Preview Changes

```bash
terraform plan
```

### Apply Configuration

```bash
terraform apply
```

This creates:

```
terraform/dataops-demo.txt
```

In real-world scenarios, Terraform is used to provision cloud resources such as storage, databases, and compute services.

---

## Final Note

This project is intentionally minimal to help you focus on **core DataOps concepts** without unnecessary complexity. Once comfortable, these principles can be extended to large-scale, production-grade data systems.
