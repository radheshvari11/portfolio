import os
import streamlit as st

DASHBOARD_URL = "https://e-commercesalesanalysis-h2iqouhkvge3k84jzz8pdz.streamlit.app/"
# Paste your GitHub repo links between the quotes
LINKS = {"retail": "", "ecommerce": "", "cleanup": ""}

st.set_page_config(page_title="Sakshi Neman | Portfolio", page_icon="📊")
st.markdown("""<style>
html{scroll-behavior:smooth}
[data-testid="stToolbar"]{display:none}
.stApp{background:#F7F5F1}
.stApp h2,.stApp h3,.stApp p{color:#23211E}
.nav{display:flex;justify-content:space-around;background:#fff;border-radius:30px;padding:10px}
.nav a{color:#23211E;text-decoration:none;font-weight:600}
.hero,.banner{position:relative;overflow:hidden;border-radius:28px;padding:44px 26px;margin:16px 0}
.hero{background:#E7E0D6}.banner{background:#5F6650}
.hero div,.banner div{position:relative;z-index:1;font-size:2.3rem;font-weight:700;line-height:1.15;color:#23211E}
.banner div{color:#fff}
.hero i,.banner i{position:absolute;border-radius:50%;animation:float 6s ease-in-out infinite}
.hero i{width:170px;height:170px;right:-40px;top:-40px;background:#5F6650;opacity:.35}
.banner i{width:200px;height:200px;right:-50px;bottom:-60px;background:#E7E0D6;opacity:.3}
@keyframes float{50%{transform:translate(-18px,22px) scale(1.12)}}
.btn{display:inline-block;background:#23211E;color:#fff!important;padding:9px 22px;border-radius:30px;text-decoration:none;margin-top:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
.card{background:#fff;border-radius:18px;padding:18px;color:#23211E;transition:.3s}
.card:hover,.card:active{transform:translateY(-6px);box-shadow:0 10px 24px #0002}
.card b{display:block;font-size:1.1rem}
.foot{background:#23211E;border-radius:24px;padding:26px;margin-top:12px}
.foot a,.foot span{display:block;color:#F7F5F1!important;text-decoration:none;padding:6px 0}
.stApp a[data-testid^="stBaseLinkButton"]{background:#23211E;border-radius:30px}
.stApp a[data-testid^="stBaseLinkButton"] p{color:#fff}
</style>""", unsafe_allow_html=True)

import base64

def art(body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180"><rect width="320" height="180" rx="14" fill="#fff"/>{body}</svg>'
    return f'<img style="width:100%;position:relative;margin-top:18px" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'

# Dashboard picture: KPI tiles, bar chart and donut
bars = "".join(f'<rect x="{22+i*30}" y="{160-h}" width="20" height="{h}" rx="3" fill="#5F6650"><animate attributeName="height" from="0" to="{h}" dur="1.2s"/><animate attributeName="y" from="160" to="{160-h}" dur="1.2s"/></rect>' for i, h in enumerate([35, 60, 48, 80, 95]))
DASH = art("".join(f'<rect x="{16+i*100}" y="14" width="88" height="34" rx="6" fill="#E7E0D6"/><rect x="{26+i*100}" y="27" width="50" height="8" rx="4" fill="#23211E"/>' for i in range(3)) + bars +
           '<circle cx="245" cy="112" r="38" fill="none" stroke="#E7E0D6" stroke-width="18"/><circle cx="245" cy="112" r="38" fill="none" stroke="#23211E" stroke-width="18" stroke-dasharray="150 239"/>')

# Cleaning picture: messy rows on the left, neat rows on the right
CLEAN = art("".join(f'<rect x="{18+x}" y="{28+i*28}" width="{w}" height="14" rx="4" fill="#C9BFB0"/>' for i, (x, w) in enumerate([(12, 80), (0, 55), (24, 90), (4, 40), (16, 70)])) +
            '<path d="M140 90h36m-12-12 12 12-12 12" stroke="#23211E" stroke-width="6" fill="none"/>' +
            "".join(f'<rect x="192" y="{28+i*28}" width="90" height="14" rx="4" fill="#5F6650"/><path d="M290 {35+i*28}l5 5 10-11" stroke="#23211E" stroke-width="3" fill="none"/>' for i in range(5)))

def html(x):
    st.markdown(x, unsafe_allow_html=True)

def cards(items):
    html('<div class="grid">' + "".join(f'<div class="card"><b>{a}</b>{b}</div>' for a, b in items) + '</div>')

html('<div id="home" class="nav">' + "".join(
    f'<a href="#{i.lower()}" target="_self">{i}</a>' for i in ["Home", "About", "Work", "Contact"]) + '</div>')
html('<div class="hero"><i></i><div>Sakshi Neman<br>Data Portfolio</div>'
     '<a class="btn" href="#work" target="_self">See my work</a>' + DASH + '</div>')
html('<div class="banner"><i></i><div>Let\'s turn data into clear decisions!</div>'
     '<a class="btn" href="mailto:sakshineman192@gmail.com">Email me</a>' + CLEAN + '</div>')

st.header("About me", anchor="about")
st.write("B.E. graduate (2025) from Mumbai, looking for entry-level data roles.")
cards([("🧹 Clean", "Excel, Power Query and Pandas"),
       ("🔍 Analyse", "SQL and Python"),
       ("📊 Present", "Power BI and Streamlit"),
       ("🤖 AI tools", "ChatGPT, Claude, Gemini")])

st.header("My work", anchor="work")
for key, name, text in [
    ("retail", "Retail Sales & Profitability", "Dashboard built with SQL, Power BI, Power Query and DAX."),
    ("ecommerce", "E-Commerce Sales Analysis", "SQL, Python and an interactive Streamlit dashboard."),
    ("cleanup", "Company Data Cleanup", "Practice project on sample data, cleaned in Excel."),
]:
    with st.container(border=True):
        st.subheader(name)
        st.write(text)
        if key == "retail":
            names = ["Overview", "Products", "Regions"]
            for n, tab in enumerate(st.tabs(names), 1):
                if os.path.exists(f"retail{n}.png"):
                    tab.image(f"retail{n}.png")
        if key == "ecommerce" and DASHBOARD_URL:
            st.link_button("Open live dashboard", DASHBOARD_URL)
        if LINKS[key]:
            st.link_button("View on GitHub", LINKS[key])

st.header("Education")
cards([("B.E. Electronics and Telecommunication", "University of Mumbai · 2025"),
       ("HSC", "Bhavan's College, Mumbai · 2021")])

st.header("Contact", anchor="contact")
html('<div class="foot">'
     '<a href="mailto:sakshineman192@gmail.com">📧 sakshineman192@gmail.com</a>'
     '<a href="tel:+919653449662">📞 +91 9653449662</a>'
     '<a href="https://github.com/radheshvari11" target="_blank">💻 github.com/radheshvari11</a>'
     '<span>📍 Mumbai, India</span></div>')
