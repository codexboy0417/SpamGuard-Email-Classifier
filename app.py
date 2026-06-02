import streamlit as st
import pickle

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="SpamGuard — Email Classifier",
    page_icon="🛡️",
    layout="centered"
)

# ----------------------------
# Load Model & Vectorizer
# ----------------------------
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ----------------------------
# Professional Custom CSS
# ----------------------------
st.markdown("""
<style>
/* ── Global Reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #F0F4F8 !important;
}

[data-testid="stMain"] {
    background-color: #F0F4F8 !important;
}

/* ── Main Card Container ── */
.block-container {
    max-width: 760px !important;
    padding: 2rem 2rem 3rem !important;
    background: #FFFFFF;
    border-radius: 16px;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.07);
    margin-top: 2rem !important;
}

/* ── Hero Header ── */
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #EEF2FF;
    color: #4F46E5;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 100px;
    margin-bottom: 12px;
}

.hero-title {
    font-size: 36px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.02em;
    margin: 0 0 8px 0;
    line-height: 1.2;
}

.hero-title span {
    color: #4F46E5;
}

.hero-sub {
    font-size: 15px;
    color: #64748B;
    margin: 0 0 24px 0;
    line-height: 1.6;
}

/* ── Stats Bar ── */
.stats-bar {
    display: flex;
    gap: 16px;
    margin-bottom: 28px;
}

.stat-chip {
    display: flex;
    align-items: center;
    gap: 8px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
    padding: 10px 16px;
    flex: 1;
}

.stat-chip .icon {
    font-size: 20px;
}

.stat-chip .label {
    font-size: 12px;
    color: #94A3B8;
    font-weight: 500;
}

.stat-chip .value {
    font-size: 14px;
    color: #0F172A;
    font-weight: 700;
}

/* ── Textarea Override ── */
textarea {
    border-radius: 12px !important;
    border: 1.5px solid #E2E8F0 !important;
    background: #F8FAFC !important;
    font-size: 15px !important;
    padding: 14px 16px !important;
    color: #0F172A !important;
    transition: border-color 0.2s !important;
}

textarea:focus {
    border-color: #6366F1 !important;
    background: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.12) !important;
    outline: none !important;
}

/* ── Primary Button ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #4F46E5 0%, #6366F1 100%) !important;
    color: #FFFFFF !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    padding: 14px 24px !important;
    border-radius: 12px !important;
    border: none !important;
    cursor: pointer !important;
    letter-spacing: 0.02em !important;
    transition: opacity 0.2s, transform 0.1s !important;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.35) !important;
}

.stButton > button:hover {
    opacity: 0.92 !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: scale(0.99) !important;
}

/* ── Result Cards ── */
.result-spam {
    background: #FFF1F1;
    border: 1.5px solid #FCA5A5;
    border-left: 5px solid #EF4444;
    border-radius: 12px;
    padding: 20px 24px;
    margin-top: 8px;
}

.result-ham {
    background: #F0FDF4;
    border: 1.5px solid #86EFAC;
    border-left: 5px solid #22C55E;
    border-radius: 12px;
    padding: 20px 24px;
    margin-top: 8px;
}

.result-title {
    font-size: 22px;
    font-weight: 800;
    margin: 0 0 4px 0;
    letter-spacing: -0.01em;
}

.result-spam .result-title { color: #B91C1C; }
.result-ham  .result-title { color: #15803D; }

.result-desc {
    font-size: 14px;
    margin: 0 0 14px 0;
}

.result-spam .result-desc { color: #DC2626; }
.result-ham  .result-desc { color: #16A34A; }

/* ── Confidence Meter ── */
.confidence-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 6px;
}

.conf-label { font-size: 12px; font-weight: 600; color: #64748B; text-transform: uppercase; letter-spacing: 0.06em; }
.conf-value { font-size: 15px; font-weight: 700; }
.result-spam .conf-value { color: #DC2626; }
.result-ham  .conf-value { color: #16A34A; }

.conf-track {
    background: #E5E7EB;
    border-radius: 100px;
    height: 8px;
    width: 100%;
    overflow: hidden;
}

.conf-fill-spam {
    background: linear-gradient(90deg, #F87171, #EF4444);
    height: 8px;
    border-radius: 100px;
    transition: width 0.6s ease;
}

.conf-fill-ham {
    background: linear-gradient(90deg, #4ADE80, #22C55E);
    height: 8px;
    border-radius: 100px;
    transition: width 0.6s ease;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E2E8F0 !important;
}

[data-testid="stSidebar"] .block-container {
    background: transparent !important;
    box-shadow: none !important;
    padding: 1.5rem 1rem !important;
    margin-top: 0 !important;
}

.sidebar-section {
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 16px;
}

.sidebar-section h4 {
    font-size: 13px;
    font-weight: 700;
    color: #0F172A;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin: 0 0 10px 0;
}

.sidebar-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 11px;
    border-radius: 100px;
    font-size: 13px;
    font-weight: 600;
    margin: 4px 0;
}

.badge-green { background: #DCFCE7; color: #15803D; }
.badge-red   { background: #FEE2E2; color: #B91C1C; }

.sample-box {
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #F59E0B;
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 13px;
    color: #78350F;
    line-height: 1.5;
    margin-top: 6px;
}

/* ── Section Label ── */
.input-label {
    font-size: 13px;
    font-weight: 700;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}

/* ── Footer ── */
.footer {
    text-align: center;
    font-size: 13px;
    color: #94A3B8;
    padding-top: 8px;
}

.footer a { color: #6366F1; text-decoration: none; }

/* ── Divider ── */
hr {
    border: none !important;
    border-top: 1px solid #E2E8F0 !important;
    margin: 24px 0 !important;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:
    st.markdown("""
    <div style="padding: 0.5rem 0 1rem;">
        <p style="font-size:22px; font-weight:800; color:#0F172A; margin:0;">🛡️ SpamGuard</p>
        <p style="font-size:13px; color:#94A3B8; margin:4px 0 0;">Email Intelligence</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <h4>🔖 Classification</h4>
        <div class="sidebar-badge badge-green">✅ Ham — Legitimate</div><br>
        <div class="sidebar-badge badge-red">🚫 Spam — Unwanted</div>
    </div>

    <div class="sidebar-section">
        <h4>⚙️ How it Works</h4>
        <p style="font-size:13px; color:#64748B; line-height:1.6; margin:0;">
            Text is vectorized using TF-IDF, then passed to a trained classifier that outputs a spam probability.
        </p>
    </div>

    <div class="sidebar-section">
        <h4>📋 Sample Spam Email</h4>
        <div class="sample-box">
            "Congratulations! You've won a FREE iPhone. Click here to claim your reward NOW."
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size:12px; color:#CBD5E1; text-align:center; margin-top:2rem;">
        v1.0 · ML-Powered · Built with Streamlit
    </p>
    """, unsafe_allow_html=True)


# ----------------------------
# Hero Header
# ----------------------------
st.markdown("""
<div class="hero-badge">🛡️ &nbsp;AI-Powered Detection</div>
<h1 class="hero-title">Detect <span>Spam Emails</span><br>Instantly</h1>
<p class="hero-sub">Paste any email content below and our machine learning model will classify it as spam or legitimate in seconds.</p>
""", unsafe_allow_html=True)

# Stats bar
st.markdown("""
<div class="stats-bar">
    <div class="stat-chip">
        <span class="icon">🎯</span>
        <div>
            <div class="label">Accuracy</div>
            <div class="value">~98%</div>
        </div>
    </div>
    <div class="stat-chip">
        <span class="icon">⚡</span>
        <div>
            <div class="label">Speed</div>
            <div class="value">&lt; 1 sec</div>
        </div>
    </div>
    <div class="stat-chip">
        <span class="icon">🤖</span>
        <div>
            <div class="label">Model</div>
            <div class="value">TF-IDF + ML</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# ----------------------------
# Input Section
# ----------------------------
st.markdown('<p class="input-label">📝 Email Content</p>', unsafe_allow_html=True)

email = st.text_area(
    label="email_input",
    label_visibility="collapsed",
    height=200,
    placeholder="Paste your email text here…  e.g. 'Dear customer, you have won a prize…'"
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    predict_clicked = st.button("🔍  Analyze Email", use_container_width=True)

# ----------------------------
# Prediction Logic
# ----------------------------
if predict_clicked:
    if email.strip() == "":
        st.warning("⚠️  Please enter some email text before analyzing.")
    else:
        with st.spinner("Analyzing your email…"):
            transformed_email = vectorizer.transform([email])
            prediction = model.predict(transformed_email)

            try:
                probability = model.predict_proba(transformed_email)[0]
                confidence = max(probability) * 100
            except Exception:
                confidence = None

        st.divider()
        st.markdown('<p class="input-label">📊 Analysis Result</p>', unsafe_allow_html=True)

        if prediction[0] == 1:
            conf_html = ""
            if confidence:
                conf_html = f"""
                <div class="confidence-row">
                    <span class="conf-label">Confidence Score</span>
                    <span class="conf-value">{confidence:.1f}%</span>
                </div>
                <div class="conf-track">
                    <div class="conf-fill-spam" style="width:{confidence:.1f}%"></div>
                </div>
                """
            st.markdown(f"""
            <div class="result-spam">
                <p class="result-title">🚫 Spam Detected</p>
                <p class="result-desc">This email shows strong indicators of being unsolicited or malicious content.</p>
                {conf_html}
            </div>
            """, unsafe_allow_html=True)
        else:
            conf_html = ""
            if confidence:
                conf_html = f"""
                <div class="confidence-row">
                    <span class="conf-label">Confidence Score</span>
                    <span class="conf-value">{confidence:.1f}%</span>
                </div>
                <div class="conf-track">
                    <div class="conf-fill-ham" style="width:{confidence:.1f}%"></div>
                </div>
                """
            st.markdown(f"""
            <div class="result-ham">
                <p class="result-title">✅ Legitimate Email</p>
                <p class="result-desc">This email appears to be genuine and safe to read.</p>
                {conf_html}
            </div>
            """, unsafe_allow_html=True)


# ----------------------------
# Footer
# ----------------------------
st.divider()
st.markdown("""
<p class="footer">
    Built with ❤️ using <strong>Streamlit</strong> &amp; <strong>Scikit-learn</strong>
    &nbsp;·&nbsp; SpamGuard v1.0
</p>
""", unsafe_allow_html=True)


# ── Run with ──────────────────────────────────────
# pip install streamlit scikit-learn
# streamlit run app.py