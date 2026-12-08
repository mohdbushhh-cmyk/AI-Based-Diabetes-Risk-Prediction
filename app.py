import streamlit as st

st.set_page_config(page_title="GlucoGuide | Diabetes Risk", page_icon="🩺", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Manrope:wght@600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:linear-gradient(135deg,#f3f8ff,#f4fbf8)}
.block-container{max-width:1100px;padding-top:2rem}
.hero{background:linear-gradient(115deg,#102a43,#176477);padding:2rem;border-radius:22px;color:white;margin-bottom:1.4rem}
.hero h1{font-family:Manrope,sans-serif;color:white;font-size:2.3rem;margin:0}
.hero p{color:#d8eaf2;margin:.5rem 0 0}
.panel{background:white;border:1px solid #e3ebf2;padding:1.3rem;border-radius:18px}
div.stButton>button{background:#087e78;color:white;border:0;border-radius:12px;font-weight:700}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><div>HEALTHCARE • MACHINE LEARNING PROJECT</div><h1>🩺 GlucoGuide</h1><p>AI-Based Diabetes Risk Prediction · Interactive screening prototype</p></div>', unsafe_allow_html=True)
left, right = st.columns([1.35, .85], gap="large")
with left:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader("Enter health information")
    st.caption("Use hypothetical values only. Do not enter identifying information.")
    with st.form("health_form"):
        x, y = st.columns(2)
        with x:
            age = st.number_input("Age (years)", 18, 100, 35)
            bmi = st.number_input("BMI (kg/m²)", 10.0, 70.0, 25.0, .5)
            glucose = st.number_input("Glucose (mg/dL)", 40, 400, 110)
        with y:
            bp = st.number_input("Systolic blood pressure (mmHg)", 70, 250, 120)
            family = st.selectbox("Family history", ["No", "Yes"])
            activity = st.selectbox("Physical activity", ["Regular", "Occasional", "Rarely"])
        submitted = st.form_submit_button("Estimate demo risk", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with right:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.subheader("About this project")
    st.write("A simple interface showing how health indicators can be collected and presented in a diabetes-risk screening workflow.")
    st.markdown("**Inputs**\\n- Age and BMI\\n- Glucose\\n- Blood pressure\\n- Family history\\n- Physical activity")
    st.info("Prototype interface only. No trained ML model is connected yet.")
    st.markdown('</div>', unsafe_allow_html=True)

if submitted:
    # Illustrative rule-based score for UI demonstration only, not a trained model.
    score = (18 if age >= 45 else 8 if age >= 35 else 2)
    score += (22 if bmi >= 30 else 12 if bmi >= 25 else 3)
    score += (35 if glucose >= 126 else 20 if glucose >= 100 else 4)
    score += (12 if bp >= 140 else 6 if bp >= 130 else 2)
    score += 10 if family == "Yes" else 0
    score += 8 if activity == "Rarely" else 3 if activity == "Occasional" else 0
    score = min(score, 100)
    category = "Higher demo indicator" if score >= 65 else "Moderate demo indicator" if score >= 35 else "Lower demo indicator"
    st.divider()
    st.subheader("Demo screening summary")
    a,b,c = st.columns(3)
    a.metric("Illustrative score", f"{score}/100")
    b.metric("Demo category", category)
    c.metric("Inputs received", "6")
    st.progress(score)
    st.warning("This is an illustrative score from simple rules, NOT a trained or clinically validated ML prediction. It cannot diagnose diabetes or guide treatment.")
st.markdown("""
<div class="panel" style="margin-top:1rem">
<h4>⚙️ Technology</h4><p>Python · Streamlit · Interactive health-data form</p>
<hr><b>Medical notice:</b> Educational demonstration only. Not a medical device, diagnosis, or substitute for professional advice.
</div>
""", unsafe_allow_html=True)
st.caption("Student project prototype · AI-Based Diabetes Risk Prediction")
