# Data generator

Generates realistic logistics operational data into MongoDB Atlas.

## Setup

1. Create a free MongoDB Atlas account at cloud.mongodb.com
2. Create a free M0 cluster
3. Copy `.env.example` to `.env` and add your connection string
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run:

```bash
python generator.py
```

## What it generates

- Orders with nested line items and delivery sub-arrays
- Carrier response events
- Delivery status update events
- Periodic sub-array deletions — simulates the EP03 problem

## Why not use sample data

The hard problems in this series only appear with
realistic messy operational data. Clean sample datasets
do not produce these problems.
