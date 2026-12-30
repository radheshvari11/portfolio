import os
import streamlit as st

DASHBOARD_URL = "https://e-commercesalesanalysis-h2iqouhkvge3k84jzz8pdz.streamlit.app/"
# Paste your GitHub repo links between the quotes
LINKS = {"retail": "", "ecommerce": "", "cleanup": ""}

st.set_page_config(page_title="Sakshi Neman | Portfolio", page_icon="📊")
st.markdown("""<style>
[data-testid="stToolbar"]{display:none}
.stApp{background:#F7F5EF}
.stApp h1,.stApp h2,.stApp h3,.stApp p{color:#142D4E}
.badge{display:inline-block;background:#142D4E;color:#fff;border-radius:50%;width:64px;height:64px;line-height:64px;text-align:center;font-weight:700;font-size:1.3rem}
.title{font-size:2.6rem;font-weight:700;line-height:1.15;color:#142D4E;margin:12px 0}
.row{background:#fff;border-radius:14px;padding:14px 18px;margin-bottom:10px;color:#142D4E;border-left:5px solid #28A6A1}
.row small{display:block;color:#5A6370}
.stApp a[data-testid^="stBaseLinkButton"]{background:#142D4E;border:0;border-radius:10px}
.stApp a[data-testid^="stBaseLinkButton"] p{color:#fff}
</style>""", unsafe_allow_html=True)

def rows(items):
    st.markdown("".join(f'<div class="row"><b>{a}</b><small>{b}</small></div>' for a, b in items),
                unsafe_allow_html=True)

st.markdown('<div class="badge">SN</div><div class="title">Hi, I\'m Sakshi Neman.<br>I turn messy data into clear reports.</div>',
            unsafe_allow_html=True)
st.write("B.E. graduate from Mumbai, looking for entry-level data roles.")
st.link_button("Email me", "mailto:sakshineman192@gmail.com")

st.header("Selected work")
for key, name, text in [
    ("retail", "Retail Sales & Profitability", "Dashboard built with SQL, Power BI, Power Query and DAX."),
    ("ecommerce", "E-Commerce Sales Analysis", "SQL, Python and an interactive Streamlit dashboard."),
    ("cleanup", "Company Data Cleanup", "Practice project on sample data, cleaned in Excel."),
]:
    st.subheader(name)
    st.write(text)
    if key == "retail":
        for n, title in enumerate(["Sales Overview", "Product Analysis", "Regional & Customer Analysis"], 1):
            if os.path.exists(f"retail{n}.png"):
                with st.expander(title, expanded=n == 1):
                    st.image(f"retail{n}.png")
    if key == "ecommerce" and DASHBOARD_URL:
        st.link_button("Open live dashboard", DASHBOARD_URL)
    if LINKS[key]:
        st.link_button("View on GitHub", LINKS[key])
    st.divider()

st.header("What I work with")
rows([("Spreadsheets", "Excel, Pivot Tables, Power Query, XLOOKUP"),
      ("Databases and BI", "SQL, Power BI, DAX"),
      ("Programming", "Python, Pandas, NumPy, Streamlit")])
st.header("Education")
rows([("B.E. Electronics and Telecommunication", "University of Mumbai · 2025"),
      ("HSC", "Bhavan's College, Mumbai · 2021")])
