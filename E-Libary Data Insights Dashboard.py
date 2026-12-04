
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ==============================
# PAGE CONFIGURATION
# ==============================

st.set_page_config(
    page_title="Library Data Insight Dashboard",
    page_icon="📚",
    layout="wide"
)


# ==============================
# LIBRARY DASHBOARD CLASS
# ==============================

class LibraryDashboard:

    def __init__(self):
        self.data = None

    # Load Dataset
    def load_data(self, file):

        try:
            self.data = pd.read_csv(file)

            required_columns = [
                "Book_ID", "Title", "Author", "Category",
                "Cabinet", "Rack", "Row", "Signal_Strength",
                "Timestamp", "Status"
            ]

            for column in required_columns:
                if column not in self.data.columns:
                    st.error("Missing column: " + column)
                    return False

            # Convert Timestamp
            self.data["Timestamp"] = pd.to_datetime(
                self.data["Timestamp"],
                errors="coerce"
            )

            # Convert numeric columns
            numeric_columns = [
                "Cabinet", "Rack", "Row", "Signal_Strength"
            ]

            for column in numeric_columns:
                self.data[column] = pd.to_numeric(
                    self.data[column],
                    errors="coerce"
                )

            # Remove missing and duplicate values
            self.data.dropna(inplace=True)
            self.data.drop_duplicates(inplace=True)

            if self.data.empty:
                st.error("Dataset is empty after cleaning.")
                return False

            return True

        except Exception as e:
            st.error("Error loading data: " + str(e))
            return False

    # Calculate Statistics
    def calculate_statistics(self):

        most_common_category = (
            self.data["Category"].value_counts().idxmax()
        )

        most_common_status = (
            self.data["Status"].value_counts().idxmax()
        )

        average_signal = np.mean(
            self.data["Signal_Strength"]
        )

        self.data["Day"] = (
            self.data["Timestamp"].dt.day_name()
        )

        busiest_day = (
            self.data["Day"].value_counts().idxmax()
        )

        return {
            "Most Common Category": most_common_category,
            "Most Common Status": most_common_status,
            "Average Signal Strength": round(average_signal, 2),
            "Busiest Day": busiest_day
        }

    # Generate Library Report
    def generate_report(self):

        return {
            "Total Books": len(self.data),
            "Total Authors": self.data["Author"].nunique(),
            "Total Categories": self.data["Category"].nunique(),
            "Total Cabinets": self.data["Cabinet"].nunique(),
            "Total Racks": self.data["Rack"].nunique(),
            "Average Signal Strength": round(
                self.data["Signal_Strength"].mean(), 2
            )
        }

    # Filter Books
    def filter_books(self, category=None, status=None):

        result = self.data.copy()

        if category and category != "All":
            result = result[
                result["Category"] == category
            ]

        if status and status != "All":
            result = result[
                result["Status"] == status
            ]

        return result

    # Display Charts
    def show_charts(self):

        # 1. Books by Category
        category_count = self.data["Category"].value_counts()

        fig, ax = plt.subplots(figsize=(8, 5))

        category_count.plot(kind="bar", ax=ax)

        ax.set_title("Books by Category")
        ax.set_xlabel("Category")
        ax.set_ylabel("Number of Books")

        plt.xticks(rotation=30)
        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        # 2. Books by Status
        status_count = self.data["Status"].value_counts()

        fig, ax = plt.subplots(figsize=(8, 5))

        status_count.plot(kind="bar", ax=ax)

        ax.set_title("Books by Status")
        ax.set_xlabel("Status")
        ax.set_ylabel("Number of Books")

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        # 3. Category Pie Chart
        fig, ax = plt.subplots(figsize=(7, 7))

        ax.pie(
            category_count,
            labels=category_count.index,
            autopct="%1.1f%%"
        )

        ax.set_title("Books Distribution by Category")

        st.pyplot(fig)
        plt.close(fig)

        # 4. Signal Strength Histogram
        fig, ax = plt.subplots(figsize=(8, 5))

        ax.hist(
            self.data["Signal_Strength"],
            bins=10
        )

        ax.set_title("Signal Strength Distribution")
        ax.set_xlabel("Signal Strength")
        ax.set_ylabel("Number of Books")

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        # 5. Books by Cabinet
        cabinet_count = (
            self.data["Cabinet"].value_counts().sort_index()
        )

        fig, ax = plt.subplots(figsize=(8, 5))

        cabinet_count.plot(kind="bar", ax=ax)

        ax.set_title("Books by Cabinet")
        ax.set_xlabel("Cabinet")
        ax.set_ylabel("Number of Books")

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        # 6. Library Activity Heatmap
        self.data["Month"] = (
            self.data["Timestamp"].dt.month
        )

        self.data["Day"] = (
            self.data["Timestamp"].dt.day_name()
        )

        heatmap_data = pd.crosstab(
            self.data["Day"],
            self.data["Month"]
        )

        days = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]

        heatmap_data = heatmap_data.reindex(
            days,
            fill_value=0
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        sns.heatmap(
            heatmap_data,
            annot=True,
            fmt="d",
            cmap="YlGnBu",
            ax=ax
        )

        ax.set_title("Library Activity by Day and Month")
        ax.set_xlabel("Month")
        ax.set_ylabel("Day")

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)


# ==============================
# MAIN STREAMLIT APPLICATION
# ==============================

st.title("📚 Library Data Insight Dashboard")

st.markdown(
    "### Library Management and Data Analytics System"
)

st.write(
    "Upload your library CSV dataset to analyze books, "
    "authors, categories, status and library activity."
)

st.divider()


# ==============================
# SIDEBAR
# ==============================

st.sidebar.title("📂 Library Dashboard")

uploaded_file = st.sidebar.file_uploader(
    "Upload Library CSV File",
    type=["csv"]
)


# ==============================
# LOAD DATA
# ==============================

if uploaded_file is not None:

    library = LibraryDashboard()

    if library.load_data(uploaded_file):

        st.success("Dataset loaded successfully!")

        # Statistics
        stats = library.calculate_statistics()

        # Report
        report = library.generate_report()

        st.divider()

        # ==============================
        # DASHBOARD METRICS
        # ==============================

        st.header("📊 Library Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Books",
            report["Total Books"]
        )

        col2.metric(
            "Total Authors",
            report["Total Authors"]
        )

        col3.metric(
            "Total Categories",
            report["Total Categories"]
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "Total Cabinets",
            report["Total Cabinets"]
        )

        col5.metric(
            "Total Racks",
            report["Total Racks"]
        )

        col6.metric(
            "Average Signal Strength",
            report["Average Signal Strength"]
        )

        st.divider()

        # ==============================
        # STATISTICS
        # ==============================

        st.header("📈 Library Statistics")

        col1, col2 = st.columns(2)

        with col1:
            st.info(
                "Most Common Category: "
                + str(stats["Most Common Category"])
            )

            st.info(
                "Most Common Status: "
                + str(stats["Most Common Status"])
            )

        with col2:
            st.info(
                "Average Signal Strength: "
                + str(stats["Average Signal Strength"])
            )

            st.info(
                "Busiest Day: "
                + str(stats["Busiest Day"])
            )

        st.divider()

        # ==============================
        # LIBRARY REPORT
        # ==============================

        st.header("📋 Library Report")

        tab1, tab2, tab3 = st.tabs([
            "Books by Category",
            "Books by Status",
            "Top 5 Authors"
        ])

        with tab1:
            st.dataframe(
                library.data["Category"].value_counts()
            )

        with tab2:
            st.dataframe(
                library.data["Status"].value_counts()
            )

        with tab3:
            st.dataframe(
                library.data["Author"].value_counts().head(5)
            )

        st.divider()

        # ==============================
        # DATASET
        # ==============================

        st.header("📚 Complete Library Dataset")

        st.dataframe(
            library.data,
            use_container_width=True
        )

        st.divider()

        # ==============================
        # FILTER BOOKS
        # ==============================

        st.header("🔍 Filter Library Books")

        col1, col2 = st.columns(2)

        categories = [
            "All"
        ] + sorted(
            library.data["Category"].astype(str).unique().tolist()
        )

        statuses = [
            "All"
        ] + sorted(
            library.data["Status"].astype(str).unique().tolist()
        )

        with col1:
            selected_category = st.selectbox(
                "Select Book Category",
                categories
            )

        with col2:
            selected_status = st.selectbox(
                "Select Book Status",
                statuses
            )

        filtered_data = library.filter_books(
            selected_category,
            selected_status
        )

        st.write(
            "Filtered Books:",
            len(filtered_data)
        )

        st.dataframe(
            filtered_data,
            use_container_width=True
        )

        # Download filtered data
        csv = filtered_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Filtered Books",
            data=csv,
            file_name="filtered_library_books.csv",
            mime="text/csv"
        )

        st.divider()

        # ==============================
        # CHARTS
        # ==============================

        st.header("📊 Library Data Visualization")

        chart_tab1, chart_tab2, chart_tab3 = st.tabs([
            "Category & Status",
            "Signal & Cabinet",
            "Activity Heatmap"
        ])

        with chart_tab1:

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Books by Category")

                category_count = (
                    library.data["Category"].value_counts()
                )

                fig, ax = plt.subplots(figsize=(7, 5))

                category_count.plot(kind="bar", ax=ax)

                ax.set_ylabel("Number of Books")
                ax.set_xlabel("Category")

                plt.xticks(rotation=30)
                plt.tight_layout()

                st.pyplot(fig)
                plt.close(fig)

            with col2:
                st.subheader("Books by Status")

                status_count = (
                    library.data["Status"].value_counts()
                )

                fig, ax = plt.subplots(figsize=(7, 5))

                status_count.plot(kind="bar", ax=ax)

                ax.set_ylabel("Number of Books")
                ax.set_xlabel("Status")

                plt.tight_layout()

                st.pyplot(fig)
                plt.close(fig)

            st.subheader("Books Distribution by Category")

            fig, ax = plt.subplots(figsize=(7, 6))

            ax.pie(
                category_count,
                labels=category_count.index,
                autopct="%1.1f%%"
            )

            st.pyplot(fig)
            plt.close(fig)

        with chart_tab2:

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Signal Strength Distribution")

                fig, ax = plt.subplots(figsize=(7, 5))

                ax.hist(
                    library.data["Signal_Strength"],
                    bins=10
                )

                ax.set_xlabel("Signal Strength")
                ax.set_ylabel("Number of Books")

                st.pyplot(fig)
                plt.close(fig)

            with col2:
                st.subheader("Books by Cabinet")

                cabinet_count = (
                    library.data["Cabinet"].value_counts().sort_index()
                )

                fig, ax = plt.subplots(figsize=(7, 5))

                cabinet_count.plot(kind="bar", ax=ax)

                ax.set_xlabel("Cabinet")
                ax.set_ylabel("Number of Books")

                st.pyplot(fig)
                plt.close(fig)

        with chart_tab3:

            st.subheader("Library Activity by Day and Month")

            heatmap_data = pd.crosstab(
                library.data["Timestamp"].dt.day_name(),
                library.data["Timestamp"].dt.month
            )

            days = [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"
            ]

            heatmap_data = heatmap_data.reindex(
                days,
                fill_value=0
            )

            fig, ax = plt.subplots(figsize=(12, 6))

            sns.heatmap(
                heatmap_data,
                annot=True,
                fmt="d",
                cmap="YlGnBu",
                ax=ax
            )

            ax.set_xlabel("Month")
            ax.set_ylabel("Day")

            st.pyplot(fig)
            plt.close(fig)

        st.divider()

        st.success("Library Dashboard Loaded Successfully!")

    else:
        st.error("Please upload a valid library CSV dataset.")

else:

    st.info(
        "👈 Please upload library_dataset_random.csv "
        "from the sidebar to open your dashboard."
    )

    st.subheader("Welcome to Library Data Insight Dashboard")

    st.write(
        "Your library analytics, reports and visualizations "
        "will appear here after uploading the CSV file."
    )

    st.markdown(
        """
        **Dashboard Features**

        - Book Management Analytics
        - Author and Category Analysis
        - Library Status Monitoring
        - Signal Strength Analysis
        - Library Activity Heatmap
        - Interactive Book Filtering
        """
    )
