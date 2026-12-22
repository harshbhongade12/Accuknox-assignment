import streamlit as st
import pandas as pd
import requests

import books_api
import student_scores
import csv_import

st.set_page_config(page_title="AccuKnox Assignment", layout="wide")
st.title("AccuKnox Assignment: Problem Statement 1")

tab1, tab2, tab3 = st.tabs(["📚 Books API → SQLite", "📊 Student Scores", "👥 CSV → SQLite"])

with tab1:
    query = st.text_input("Search books about", "python")
    limit = st.slider("Number of books", 5, 50, 10)
    if st.button("Fetch and Save", key="books"):
        try:
            books_api.init_db()
            new_rows = books_api.save_books(books_api.fetch_books(query, limit))
            st.success(f"{new_rows} new books saved.")
        except requests.RequestException as e:
            st.error(f"API error: {e}")
    books_api.init_db()
    st.dataframe(pd.DataFrame(books_api.get_books(),
                              columns=["ID", "Title", "Author", "Year"]),
                 use_container_width=True)

with tab2:
    if st.button("Fetch Scores and Plot", key="scores"):
        data = student_scores.fetch_scores()
        avg = student_scores.calculate_average(data)
        st.metric("Average Score", f"{avg:.2f}")
        st.dataframe(pd.DataFrame(data), use_container_width=True)
        st.pyplot(student_scores.create_chart(data, avg))

with tab3:
    uploaded = st.file_uploader("Upload users CSV", type="csv")
    path = "users.csv"
    if uploaded:
        path = "uploaded_users.csv"
        with open(path, "wb") as f:
            f.write(uploaded.getbuffer())
    if st.button("Import to SQLite", key="csv"):
        csv_import.init_db()
        ins, skip = csv_import.import_csv(path)
        st.success(f"Inserted: {ins}, Skipped duplicates: {skip}")
    csv_import.init_db()
    st.dataframe(pd.DataFrame(csv_import.get_users(),
                              columns=["ID", "Name", "Email"]),
                 use_container_width=True)