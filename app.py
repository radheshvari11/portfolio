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
.hero{background:#E7E0D6;padding:20px 20px 16px}
.hero div{font-size:1.8rem}.hero p{margin:6px 0 0;position:relative}
.hero img{display:block;max-width:100%;margin:10px auto 0!important}
.hero .btn{margin-top:8px;padding:6px 16px}.banner{background:#5F6650}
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

def art(body, width=320):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 180"><rect width="{width}" height="180" rx="14" fill="#fff"/>{body}</svg>'
    return f'<img style="width:100%;position:relative;margin-top:18px" src="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}">'

# Animated dashboard picture
def loop(attr, values, dur):
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" repeatCount="indefinite"/>'

COLORS = ["#F2A65A", "#E76F51", "#2A9D8F", "#E9C46A", "#6C63FF"]
bars = "".join(
    f'<rect x="{24+i*28}" y="{165-h}" width="18" height="{h}" rx="5" fill="{COLORS[i]}">'
    + loop("height", f"{h};{h+22};{h}", 2 + i * 0.3) + loop("y", f"{165-h};{143-h};{165-h}", 2 + i * 0.3) + '</rect>'
    for i, h in enumerate([28, 46, 36, 58, 70]))
tiles = "".join(
    f'<g><rect x="{16+i*100}" y="12" width="88" height="34" rx="10" fill="{c}"/><rect x="{28+i*100}" y="25" width="48" height="8" rx="4" fill="#fff"/>'
    + f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="{2+i*0.5}s" repeatCount="indefinite"/></g>'
    for i, c in enumerate(["#6C63FF", "#2A9D8F", "#E76F51"]))
donut = ('<g><circle cx="248" cy="122" r="36" fill="none" stroke="#2A9D8F" stroke-width="18"/>'
         '<circle cx="248" cy="122" r="36" fill="none" stroke="#F2A65A" stroke-width="18" stroke-dasharray="90 136"/>'
         '<circle cx="248" cy="122" r="36" fill="none" stroke="#6C63FF" stroke-width="18" stroke-dasharray="50 176" stroke-dashoffset="-90"/>'
         '<animateTransform attributeName="transform" type="rotate" from="0 248 122" to="360 248 122" dur="8s" repeatCount="indefinite"/></g>')
line = ('<polyline points="24,92 60,76 96,84 132,62 172,70" fill="none" stroke="#E76F51" stroke-width="4" stroke-linecap="round" stroke-dasharray="180">'
        + loop("stroke-dashoffset", "180;0;0;180", 4) + '</polyline>')
DASH = art(f'<g transform="translate(60 0)">{tiles + bars + donut + line}</g>', 440)

def html(x):
    st.markdown(x, unsafe_allow_html=True)

def cards(items):
    html('<div class="grid">' + "".join(f'<div class="card"><b>{a}</b>{b}</div>' for a, b in items) + '</div>')

html('<div id="home" class="nav">' + "".join(
    f'<a href="#{i.lower()}" target="_self">{i}</a>' for i in ["Home", "About", "Work", "Contact"]) + '</div>')
html('<div class="hero"><i></i><div>Hi, I\'m Sakshi</div><p>Turning messy data into clear stories</p>'
     '<a class="btn" href="#work" target="_self">See my work</a>' + DASH + '</div>')
html('<div class="banner"><i></i><div>Let\'s turn data into clear decisions!</div>'
     '<a class="btn" href="mailto:sakshineman192@gmail.com">Email me</a></div>')

st.header("About me", anchor="about")
st.write("B.E. graduate (2025) from Mumbai, looking for entry-level data roles.")
cards([("Clean", "Excel, Power Query and Pandas"),
       ("Analyse", "SQL and Python"),
       ("Present", "Power BI and Streamlit"),
       ("AI tools", "ChatGPT, Claude, Gemini")])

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
            for n, title in enumerate(["Sales Overview", "Product Analysis", "Regional & Customer Analysis"], 1):
                if os.path.exists(f"retail{n}.png"):
                    with st.expander(title):
                        st.image(f"retail{n}.png")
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
