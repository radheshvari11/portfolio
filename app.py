import os
import streamlit as st

# Paste your live Streamlit dashboard link
DASHBOARD_URL = "https://e-commercesalesanalysis-h2iqouhkvge3k84jzz8pdz.streamlit.app/"
# Paste your GitHub repo links between the quotes
LINKS = {"cleanup": "", "retail": "", "ecommerce": ""}

st.set_page_config(page_title="Sakshi Neman | Portfolio", page_icon="📊")
st.markdown("""<style>
[data-testid="stToolbar"]{display:none}
.stApp{background:linear-gradient(180deg,#0B1A30,#142D4E)}
.stApp h1,.stApp h2,.stApp p,.stApp label,.stApp [data-testid="stMetricValue"],.stApp button[role="tab"]{color:#fff}
[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(255,255,255,.06);border-radius:14px}
.chip{display:inline-block;background:#28A6A1;color:#fff;padding:6px 14px;border-radius:20px;margin:4px;font-size:.9rem}
.stApp a[kind]{background:#28A6A1;border:0}
.hero{background:linear-gradient(135deg,#142D4E,#28A6A1);padding:2rem 1.5rem;border-radius:16px;margin-bottom:1rem}
.hero h1,.hero p{color:#fff;margin:0;padding:0}
h3{color:#28A6A1}
</style>
<div class="hero"><h1>Sakshi Mangesh Neman</h1>
<p>Data Operations and Data Analysis</p>
<p>Mumbai, India · sakshineman192@gmail.com</p></div>""", unsafe_allow_html=True)

x, y, z = st.columns(3)
x.metric("Projects", "3")
y.metric("Degree", "B.E.")
z.metric("Batch", "2025")

about, projects = st.tabs(["About", "Projects"])

with about:
    st.write("B.E. Electronics and Telecommunication graduate (2025), interested in data operations "
             "and data analysis, with a focus on data accuracy and structured work.")
    st.subheader("Skills")
    skills = ["Excel", "Pivot Tables", "Power Query", "SQL", "Power BI", "Python", "Pandas", "Streamlit"]
    st.markdown("".join(f'<span class="chip">{k}</span>' for k in skills), unsafe_allow_html=True)

with projects:
    for key, name, text in [
        ("cleanup", "🧹 Company Data Cleanup (practice project, sample data)",
         "Cleaned a company list, flagged duplicates and missing fields, and summarised it in Excel."),
        ("retail", "📈 Retail Sales & Profitability Dashboard",
         "Power BI dashboard using SQL, Power Query and DAX."),
        ("ecommerce", "🛒 E-Commerce Sales Analysis",
         "Sales and customer analysis using SQL, Python and Streamlit."),
    ]:
        with st.container(border=True):
            st.subheader(name)
            st.write(text)
            if LINKS[key]:
                st.link_button("View on GitHub", LINKS[key])
            if key == "ecommerce" and DASHBOARD_URL:
                st.link_button("Open live dashboard", DASHBOARD_URL)
            if key == "retail" and os.path.exists("retail1.png"):
                st.image("retail1.png", caption="Sales Overview")
                left, right = st.columns(2)
                for col, path, title in [(left, "retail2.png", "Product Analysis"),
                                         (right, "retail3.png", "Regional & Customer Analysis")]:
                    if os.path.exists(path):
                        col.image(path, caption=title)
