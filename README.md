# Library Dashboard

## Objective
The **Library Dashboard** project is designed to analyze and visualize data from an RFID-based (or similar signal-based) library book tracking system. It reads book records from a CSV file, cleans and validates the data, computes summary statistics, generates a text-based report, and produces a set of charts to help library staff understand book distribution, status, and activity patterns.

## Requirements
To run this project, the following Python libraries are required:

- `pandas` — for reading, cleaning, and manipulating tabular data
- `numpy` — for numerical calculations (e.g., averages)
- `matplotlib` — for plotting charts
- `seaborn` — for the day/month activity heatmap

Install them with:
```bash
pip install pandas numpy matplotlib seaborn
```

Additionally, a CSV file named `library_dataset_random.csv` must be present in the working directory, containing at least the following columns:

| Column           | Description                                  |
|------------------|-----------------------------------------------|
| Book_ID          | Unique identifier for each book               |
| Title            | Title of the book                             |
| Author           | Author of the book                            |
| Category         | Genre/category of the book                    |
| Cabinet          | Cabinet number where the book is stored       |
| Rack             | Rack number within the cabinet                |
| Row              | Row number within the rack                    |
| Signal_Strength  | Signal strength reading (numeric)             |
| Timestamp        | Date/time of the last recorded scan           |
| Status           | Current status of the book (e.g., Available, Missing) |

## Explanation of the Code

### 1. Class Definition — `LibraryDashboard`
The entire dashboard logic is wrapped inside a single class, `LibraryDashboard`, which keeps the loaded dataset (`self.data`) and all related operations together.

### 2. `load_data(file_path)`
- Reads the CSV file into a pandas DataFrame.
- Verifies that all required columns exist; if any are missing, it prints an error and stops.
- Converts `Timestamp`, `Cabinet`, `Rack`, `Row`, and `Signal_Strength` into proper numeric/datetime types, coercing invalid values to `NaN`.
- Drops rows containing missing values and removes duplicate rows to ensure clean data.
- Prints a confirmation message along with the total number of valid book records loaded.

### 3. `calculate_statistics()`
- Identifies the most common **category** and **status** in the dataset.
- Calculates the **average signal strength** across all records.
- Extracts the day of the week from each timestamp and determines the **busiest day** (the day with the most recorded activity).
- Prints all of these statistics in a readable format.

### 4. `filter_books(condition)`
- Accepts a pandas query string (e.g., `"Category == 'Fiction'"`).
- Filters the dataset based on that condition and prints/returns the matching rows.
- Useful for quickly finding books that match a specific category, status, or location.

### 5. `generate_report()`
- Prints a summary report including:
  - Total number of books, authors, categories, cabinets, and racks
  - Average signal strength
  - Book counts broken down by category and by status
  - The top 5 most frequent authors

### 6. `show_charts()`
Generates several visualizations using `matplotlib` and `seaborn`:
- **Bar chart** — Books by Category
- **Bar chart** — Books by Status
- **Pie chart** — Percentage distribution of books by Category
- **Histogram** — Distribution of Signal Strength values
- **Bar chart** — Books by Cabinet
- **Heatmap** — Library activity by Day of Week vs. Month, showing when the library/system is busiest

### 7. Script Execution
At the bottom of the script:
```python
library = LibraryDashboard()
if library.load_data("library_dataset_random.csv"):
    library.calculate_statistics()
    library.generate_report()
    library.show_charts()
    library.filter_books("Category == 'Fiction'")
    library.filter_books("Status == 'Missing'")
```
This creates an instance of the dashboard, loads the data, and — only if loading succeeds — runs the statistics, report, charts, and two example filters (Fiction books, and Missing books).

## Conclusion
The **Library Dashboard** script provides a simple, end-to-end pipeline for turning raw library tracking data into meaningful insights. It handles data cleaning automatically, summarizes key statistics, produces a detailed text report, and visualizes trends such as category distribution, book status, signal strength, and activity patterns over time. This makes it a practical tool for librarians or administrators to monitor collection health, spot missing books, and understand usage patterns at a glance.
