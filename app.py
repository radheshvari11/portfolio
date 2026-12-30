import pandas as pd
import streamlit as st

# Paste your GitHub repo links between the quotes
LINKS = {"cleanup": "", "retail": "", "ecommerce": ""}

st.set_page_config(page_title="Sakshi Neman | Portfolio", page_icon="📊")
st.title("Sakshi Mangesh Neman")
st.write("Mumbai, India · sakshineman192@gmail.com")

about, projects, demo = st.tabs(["About", "Projects", "Data Cleanup Demo"])

with about:
    st.write("B.E. Electronics and Telecommunication graduate (2025), interested in data operations "
             "and data analysis, with a focus on data accuracy and structured work.")
    st.subheader("Skills")
    st.write("Excel (Pivot Tables, Power Query, XLOOKUP) · SQL · Power BI · Python (Pandas, NumPy) · Streamlit")

with projects:
    for key, name, text in [
        ("cleanup", "Company Data Cleanup (practice project, sample data)",
         "Cleaned a company list, flagged duplicates and missing fields, and summarised it in Excel."),
        ("retail", "Retail Sales & Profitability Dashboard",
         "Power BI dashboard using SQL, Power Query and DAX."),
        ("ecommerce", "E-Commerce Sales Analysis",
         "Sales and customer analysis using SQL, Python and Streamlit."),
    ]:
        st.subheader(name)
        st.write(text)
        if LINKS[key]:
            st.link_button("View on GitHub", LINKS[key])

with demo:
    st.write("Upload a file with Company, City and Industry columns. Use sample data only.")
    file = st.file_uploader("Excel or CSV", type=["xlsx", "csv"])
    if file:
        df = pd.read_csv(file) if file.name.endswith(".csv") else pd.read_excel(file)
        if not {"Company", "City", "Industry"} <= set(df.columns):
            st.error("The file needs Company, City and Industry columns.")
        else:
            for col in ["Company", "City"]:
                df[col] = df[col].str.strip().str.title()
            clean = df.drop_duplicates(subset="Company")
            a, b, c = st.columns(3)
            a.metric("Raw records", len(df))
            b.metric("Duplicates", len(df) - len(clean))
            c.metric("Unique", len(clean))
            st.bar_chart(clean["Industry"].value_counts())
            st.dataframe(clean, hide_index=True)
            st.download_button("Download clean CSV", clean.to_csv(index=False), "clean_data.csv")
