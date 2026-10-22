import streamlit as st
from utils import load

st.set_page_config(page_title="SkillBridge", page_icon="🌉", layout="wide")
st.title("🌉 SkillBridge – Skill Exchange Platform")
st.caption("SDG 17 – Partnerships for the Goals")

st.markdown("""
**SkillBridge** is a peer-to-peer platform where people **offer skills**, **discover skills to learn**,
**exchange them**, and **review each other**. All data is stored in CSV files and managed through
this Streamlit app.

### 🌍 SDG 17 connection
SDG 17 is about building partnerships. On SkillBridge a participant contributes a skill while learning
another from someone else, creating a mutually beneficial partnership built on shared knowledge, not money.
""")

p, s, e, r = (load(f) for f in ["skill_providers.csv", "skills.csv", "skill_exchanges.csv", "reviews_ratings.csv"])
c1, c2, c3, c4 = st.columns(4)
c1.metric("Skill providers", len(p))
c2.metric("Skills available", len(s))
c3.metric("Exchanges", len(e))
c4.metric("Avg review rating", round(r["Rating"].mean(), 2) if len(r) else "–")

st.subheader("Platform flow")
st.info("👥 Skill Providers  →  🎓 Skills  →  🔄 Skill Exchanges  →  ⭐ Reviews & Ratings")

st.subheader("Navigate")
n1, n2, n3, n4 = st.columns(4)
n1.page_link("pages/1_Skill_Providers.py", label="Skill Providers", icon="👥")
n2.page_link("pages/2_Skills.py", label="Skills", icon="🎓")
n3.page_link("pages/3_Skill_Exchanges.py", label="Skill Exchanges", icon="🔄")
n4.page_link("pages/4_Reviews_Ratings.py", label="Reviews & Ratings", icon="⭐")

st.caption("Team: Madhava (Providers) · Seshaditya (Skills) · Maheswar (Exchanges) · Vinith (Reviews & Ratings)")
