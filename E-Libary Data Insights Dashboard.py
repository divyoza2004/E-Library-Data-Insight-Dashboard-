
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class LibraryDashboard:

    def __init__(self):
        self.data = None

    # Load Dataset
    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)

            required_columns = [
                "Book_ID", "Title", "Author", "Category",
                "Cabinet", "Rack", "Row", "Signal_Strength",
                "Timestamp", "Status"
            ]

            for column in required_columns:
                if column not in self.data.columns:
                    print("Missing column:", column)
                    return False

            self.data["Timestamp"] = pd.to_datetime(
                self.data["Timestamp"], errors="coerce"
            )

            numeric_columns = [
                "Cabinet", "Rack", "Row", "Signal_Strength"
            ]

            for column in numeric_columns:
                self.data[column] = pd.to_numeric(
                    self.data[column], errors="coerce"
                )

            self.data.dropna(inplace=True)
            self.data.drop_duplicates(inplace=True)

            if self.data.empty:
                print("Dataset is empty after cleaning.")
                return False

            print("Data loaded successfully.")
            print("Total books:", len(self.data))

            return True

        except FileNotFoundError:
            print("CSV file not found. Check file path.")
            return False

        except Exception as e:
            print("Error loading data:", e)
            return False

    # Calculate Statistics
    def calculate_statistics(self):

        most_common_category = self.data["Category"].value_counts().idxmax()

        most_common_status = self.data["Status"].value_counts().idxmax()

        average_signal = np.mean(self.data["Signal_Strength"])

        self.data["Day"] = self.data["Timestamp"].dt.day_name()

        busiest_day = self.data["Day"].value_counts().idxmax()

        print("\n========== STATISTICS ==========")

        print("Most common category:", most_common_category)
        print("Most common status:", most_common_status)
        print("Average signal strength:", round(average_signal, 2))
        print("Busiest day:", busiest_day)

    # Filter Books
    def filter_books(self, condition):

        try:
            result = self.data.query(condition)

            print("\n========== FILTERED DATA ==========")
            print(result)

            return result

        except Exception as e:
            print("Filtering error:", e)
            return None

    # Generate Library Report
    def generate_report(self):

        print("\n========== LIBRARY REPORT ==========")

        print("Total Books:", len(self.data))

        print("Total Authors:", self.data["Author"].nunique())

        print("Total Categories:", self.data["Category"].nunique())

        print("Total Cabinets:", self.data["Cabinet"].nunique())

        print("Total Racks:", self.data["Rack"].nunique())

        print(
            "Average Signal Strength:",
            round(self.data["Signal_Strength"].mean(), 2)
        )

        print("\nBooks by Category:")
        print(self.data["Category"].value_counts())

        print("\nBooks by Status:")
        print(self.data["Status"].value_counts())

        print("\nTop 5 Authors:")
        print(self.data["Author"].value_counts().head(5))

    # Display Charts
    def show_charts(self):

        # 1. Books by Category
        category_count = self.data["Category"].value_counts()

        plt.figure(figsize=(8, 5))
        category_count.plot(kind="bar")

        plt.title("Books by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Books")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

        # 2. Books by Status
        status_count = self.data["Status"].value_counts()

        plt.figure(figsize=(7, 5))
        status_count.plot(kind="bar")

        plt.title("Books by Status")
        plt.xlabel("Status")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()

        # 3. Category Pie Chart
        plt.figure(figsize=(7, 7))

        plt.pie(
            category_count,
            labels=category_count.index,
            autopct="%1.1f%%"
        )

        plt.title("Books Distribution by Category")
        plt.show()

        # 4. Signal Strength Histogram
        plt.figure(figsize=(8, 5))

        plt.hist(self.data["Signal_Strength"], bins=10)

        plt.title("Signal Strength Distribution")
        plt.xlabel("Signal Strength")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()

        # 5. Books by Cabinet
        cabinet_count = self.data["Cabinet"].value_counts().sort_index()

        plt.figure(figsize=(8, 5))
        cabinet_count.plot(kind="bar")

        plt.title("Books by Cabinet")
        plt.xlabel("Cabinet")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()

        # 6. Library Activity Heatmap

        # CORRECTED: dt.month does not require parentheses
        self.data["Month"] = self.data["Timestamp"].dt.month

        self.data["Day"] = self.data["Timestamp"].dt.day_name()

        heatmap_data = pd.crosstab(
            self.data["Day"],
            self.data["Month"]
        )

        days = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]

        heatmap_data = heatmap_data.reindex(
            days, fill_value=0
        )

        plt.figure(figsize=(10, 5))

        sns.heatmap(
            heatmap_data,
            annot=True,
            fmt="d",
            cmap="YlGnBu"
        )

        plt.title("Library Activity by Day and Month")
        plt.xlabel("Month")
        plt.ylabel("Day")
        plt.tight_layout()
        plt.show()

# Main Program

library = LibraryDashboard()

if library.load_data("library_dataset_random.csv"):

    library.calculate_statistics()

    library.generate_report()

    library.show_charts()

    # Filter Fiction Books
    library.filter_books("Category == 'Fiction'")

    # Filter Missing Books
    library.filter_books("Status == 'Missing'")
