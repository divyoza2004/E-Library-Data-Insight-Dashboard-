import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

    
class LibraryDashboard:

    def __init__(self):
        self.data = None

    def load_data(self, file_path):
        self.data = pd.read_csv(file_path)
        required_columns = ["Book_ID","Title","Author","Category","Cabinet","Rack","Row","Signal_Strength","Timestamp","Status"]

        for column in required_columns:
            if column not in self.data.columns:
                print("Missing column:", column)
                return False
        self.data["Timestamp"] = pd.to_datetime(self.data["Timestamp"],errors="coerce")
        self.data["Cabinet"] = pd.to_numeric(self.data["Cabinet"],errors="coerce")
        self.data["Rack"] = pd.to_numeric(self.data["Rack"],errors="coerce")
        self.data["Row"] = pd.to_numeric(self.data["Row"],errors="coerce")
        self.data["Signal_Strength"] = pd.to_numeric(self.data["Signal_Strength"],errors="coerce")
        self.data.dropna(inplace=True)
        self.data.drop_duplicates(inplace=True)
        print("Data loaded successfully.")
        print("Total books:", len(self.data))
        return True
    def calculate_statistics(self):
        most_common_category = (self.data["Category"].value_counts().idxmax())
        most_common_status = (self.data["Status"].value_counts().idxmax())
        average_signal = np.mean(self.data["Signal_Strength"])
        self.data["Day"] = (self.data["Timestamp"].dt.day_name())
        busiest_day = (self.data["Day"].value_counts().idxmax())
        print("\n========== STATISTICS ==========")
        print("Most common category:",most_common_category)
        print("Most common status:",most_common_status)
        print("Average signal strength:",round(average_signal, 2))
        print("Busiest day:",busiest_day)
    def filter_books(self, condition):
        result = self.data.query(condition)
        print("\n========== FILTERED DATA ==========")
        print(result)
        return result
    def generate_report(self):
        print("\n========== LIBRARY REPORT ==========")
        print("Total Books:",len(self.data))
        print("Total Authors:",self.data["Author"].nunique())
        print("Total Categories:",self.data["Category"].nunique())
        print("Total Cabinets:",self.data["Cabinet"].nunique())
        print("Total Racks:",self.data["Rack"].nunique())
        print("Average Signal Strength:",round(self.data["Signal_Strength"].mean(),2))
        print("\nBooks by Category:")
        print(self.data["Category"].value_counts())
        print("\nBooks by Status:")
        print(self.data["Status"].value_counts())
        print("\nTop 5 Authors:")
        print(self.data["Author"].value_counts().head(5))
    def show_charts(self):
        category_count = (self.data["Category"].value_counts())
        plt.figure(figsize=(8, 5))
        category_count.plot(kind="bar")
        plt.title("Books by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Books")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()
        status_count = (self.data["Status"].value_counts())
        plt.figure(figsize=(7, 5))
        status_count.plot(kind="bar")
        plt.title("Books by Status")
        plt.xlabel("Status")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()
        plt.figure(figsize=(7, 7))
        plt.pie(category_count,labels=category_count.index,autopct="%1.1f%%")
        plt.title("Books Distribution by Category")
        plt.show()
        plt.figure(figsize=(8, 5))
        plt.hist(self.data["Signal_Strength"],bins=10)
        plt.title("Signal Strength Distribution")
        plt.xlabel("Signal Strength")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()
        cabinet_count = (self.data["Cabinet"].value_counts().sort_index())
        plt.figure(figsize=(8, 5))
        cabinet_count.plot(kind="bar")
        plt.title("Books by Cabinet")
        plt.xlabel("Cabinet")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.show()
        self.data["Month"] = (self.data["Timestamp"].dt.month())
        self.data["Day"] = (self.data["Timestamp"].dt.day_name())
        heatmap_data = pd.crosstab(self.data["Day"],self.data["Month"])
        days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        heatmap_data = heatmap_data.reindex(days,fill_value=0)
        plt.figure(figsize=(10, 5))
        sns.heatmap(heatmap_data,annot=True,fmt="d")
        plt.title("Library Activity by Day and Month")
        plt.xlabel("Month")
        plt.ylabel("Day")
        plt.tight_layout()
        plt.show()
library = LibraryDashboard()
if library.load_data(
    "library_dataset_random.csv"
):
    library.calculate_statistics()
    library.generate_report()
    library.show_charts()
    library.filter_books("Category == 'Fiction'")
    library.filter_books("Status == 'Missing'")