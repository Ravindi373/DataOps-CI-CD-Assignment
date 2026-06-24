# DataOps CI/CD Learning Project

## Overview

This repository was developed as a **learning-focused DataOps project** to demonstrate how modern DevOps practices can be applied to data engineering workflows.

It was intentionally kept simple and was **not designed for production use**. Instead, the project provided a practical way to understand how to build, test, and automate data pipelines in a structured and reproducible manner.

---

## Learning Outcomes

By completing this project, the following skills were practiced:

* Built a basic **Python-based ETL pipeline**
* Cleaned and transformed raw datasets
* Implemented **data quality tests**
* Automated workflows using **GitHub Actions (CI/CD)**
* Containerized the pipeline using **Docker**
* Applied **Terraform** as a simple Infrastructure as Code (IaC) example

---

## Purpose of the Project

In real-world data engineering, pipelines need to be:

* Easy to run
* Reliable and testable
* Safe to modify

This project demonstrated how **DataOps practices** bring software engineering principles into data workflows, allowing teams to detect issues early and deliver reliable data.

The implementation focused on key concepts:

* **ETL** – Extract, transform, and load data
* **Testing** – Validating processed data
* **CI/CD** – Automating testing workflows
* **Docker** – Ensuring consistent environments
* **Terraform** – Defining infrastructure using code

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

## Component Description

| Path/File                  | Description                                            |
| -------------------------- | ------------------------------------------------------ |
| `data/raw/customers.csv`   | Provided the raw dataset used in the pipeline          |
| `data/processed/`          | Stored the cleaned output data                         |
| `src/etl.py`               | Contained the ETL pipeline logic                       |
| `tests/test_etl.py`        | Verified that the processed dataset had no null values |
| `.github/workflows/ci.yml` | Automated the CI workflow                              |
| `Dockerfile`               | Defined the container environment                      |
| `terraform/main.tf`        | Demonstrated Infrastructure as Code                    |
| `requirements.txt`         | Listed required Python dependencies                    |

---

## ETL Pipeline

The ETL pipeline was implemented in `src/etl.py` and followed three main steps:

### 1. Extract

The script read raw customer data from:

```
data/raw/customers.csv
```

### 2. Transform

The dataset was cleaned by removing rows containing missing values.

### 3. Load

The cleaned data was saved to:

```
data/processed/cleaned_customer.csv
```

This demonstrated a key DataOps principle:
**pipelines should be simple, repeatable, and testable.**

---

## Setup Process

### 1. Project Initialization

The project structure was created and initialized using Git:

```bash
mkdir dataops-ci-cd-assignment
cd dataops-ci-cd-assignment
git init
```

Directories were created as follows:

```bash
mkdir -p data/raw data/processed src tests terraform .github/workflows
```

---

### 2. Virtual Environment Setup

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

### 3. Dependency Installation

```bash
pip install -r requirements.txt
```

---

## Running the ETL Pipeline

The ETL process was executed using:

```bash
python src/etl.py
```

Expected output:

```
ETL process completed successfully.
```

The processed dataset was generated at:

```
data/processed/cleaned_customer.csv
```

---

## Running Tests

The ETL pipeline was executed before running tests:

```bash
python src/etl.py
```

Tests were then run using:

```bash
pytest
```

### Test Objective

The test ensured that the processed dataset contained **no missing/null values**.

### Importance of Testing

* Prevented data pipeline errors
* Provided quick feedback on code changes
* Ensured reliability before merging code

---

## CI/CD Implementation

The CI/CD workflow was defined in:

```
.github/workflows/ci.yml
```

The pipeline automatically:

* Checked out the repository
* Set up the Python environment
* Installed dependencies
* Ran the ETL pipeline
* Executed tests

This ensured that all changes were validated before being merged.

---

## Docker Implementation

Docker was used to ensure consistency across environments.

### Build Image

```bash
docker build -t dataops-etl .
```

### Run Container

```bash
docker run dataops-etl
```

The container successfully executed the ETL pipeline.

---

## Terraform Usage

Terraform was used as a basic Infrastructure as Code example.

Commands executed:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

This created a local file:

```
terraform/dataops-demo.txt
```

This demonstrated how infrastructure can be managed using code.

---

## Conclusion

This project was intentionally kept minimal to focus on **core DataOps concepts**. It provided a clear understanding of how data pipelines can be built, tested, and automated using industry-relevant tools and practices.

Git Repository :
```bash
https://github.com/Ravindi373/DataOps-CI-CD-Assignment.git
```

