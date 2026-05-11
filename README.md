# IU Python Project — Ideal Function Classification

This project was created as part of the IU Python Programming module.

The application loads training, ideal, and test datasets from CSV files into an SQLite database using SQLAlchemy. It then determines the best matching ideal functions for the training data using least squares and classifies test data points against the selected ideal functions.

Interactive visualizations are generated using Bokeh.

---

# Features

- Load CSV datasets into SQLite
- SQLAlchemy ORM database structure
- Selection of best matching ideal functions
- Classification of test data points
- Interactive Bokeh visualizations
- Unit testing with pytest

---

# Project Structure

```text
repo/
├── dataset/
│   ├── train.csv
│   ├── ideal.csv
│   └── test.csv
│
├── src/
│   ├── data_loader.py
│   ├── database.py
│   ├── exceptions.py
│   ├── function_selector.py
│   ├── main.py
│   ├── models.py
│   ├── test_mapper.py
│   └── visualizer.py
│
├── tests/
│   ├── test_database.py
│   ├── test_function_selector.py
│   └── test_test_mapper.py
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# Installation

## Create virtual environment

### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

---

# Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Run the project from the repository root:

```bash
python src/main.py
```

The application will:

1. Load CSV datasets
2. Create/reset the SQLite database
3. Store datasets in database tables
4. Determine the best matching ideal functions
5. Classify test data points
6. Generate Bokeh visualizations

---

# Generated Output

## SQLite Database

```text
functions.db
```

Contains:

- training_data
- ideal_functions
- test_data
- selected_ideal_functions
- test_results

---

## Visualization Dashboard

```text
output/dataset_visualization.html
```

Contains:

- Training data visualization
- Ideal function visualization
- Raw test data visualization
- Selected ideal functions
- Classified test points

---

# Running Unit Tests

Run all tests:

```bash
pytest
```

Verbose mode:

```bash
pytest -v
```

---

# Technologies Used

- Python 3
- Pandas
- SQLAlchemy
- SQLite
- NumPy
- Bokeh
- Pytest

---

# Function Selection Method

The application compares each training function against all 50 ideal functions using the least squares method.

The ideal function with the smallest total error is selected.

The least squares calculation is:

```text
Σ(training_y - ideal_y)²
```

---

# Test Point Classification

Each test point is compared against the selected ideal functions.

A point is assigned only if:

```text
delta_y <= max_deviation * sqrt(2)
```

Where:

- `delta_y` is the vertical distance between the point and the ideal function
- `max_deviation` is the maximum deviation observed during training function matching