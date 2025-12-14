import streamlit as st
import plotly.express as px
from services.dataset_manager import DatasetManager


def main():
    st.title("Datasets Overview")

    # Check login
    if not st.session_state.get("logged_in"):
        st.warning("Please log in first.")
        return

    manager = DatasetManager()
    df = manager.get_all_datasets()

    if df.empty:
        st.info("No datasets available.")
        manager.close()
        return

    # Show datasets table
    st.subheader("All datasets")
    st.dataframe(df, use_container_width=True)

    # Dataset size chart
    st.subheader("Dataset size (MB)")
    if "name" in df.columns and "size_mb" in df.columns:
        fig = px.bar(df, x="name", y="size_mb", title="Dataset size in MB")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Missing columns for size chart.")

    # Dataset rows chart
    st.subheader("Number of rows")
    if "name" in df.columns and "num_rows" in df.columns:
        fig = px.bar(df, x="name", y="num_rows", title="Rows per dataset")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Missing columns for rows chart.")

    manager.close()


if __name__ == "__main__":
    main()
