# TEST 3: CSV Processing

## Overview

This script processes a CSV file containing real estate data and filters properties sold below the average price per square foot.

---

## Logic

* Read input CSV
* some rows have sqft = 0, remove them
* Calculate price per sqft
* Compute average
* Filter rows below average
* Write output CSV

---

## Setup

```bash
pip install pandas
```

---

## Run

```bash
python3 test3.py
```

---

## Input Requirements

CSV should contain:

* price
* sqft

(Note: Column names can be adjusted in script if different)

---

## Output

* New CSV file with filtered records

---

## Notes

* Simple implementation using pandas
* Can be extended for large datasets using chunk processing
