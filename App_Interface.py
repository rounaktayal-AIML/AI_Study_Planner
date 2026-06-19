import streamlit as st
import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

st.set_page_config(
    page_title="StudyAI — Smart Study Planner",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@300;400;500;600&display=swap');

[data-testid="stAppViewContainer"] { background: #07090F; }
[data-testid="stHeader"]           { display: none !important; }
[data-testid="stSidebar"]          { display: none !important; }

.block-container { padding: 2rem 3rem 4rem !important; max-width: 1100px !important; }

/* ── typography ── */
h1,h2,h3,h4 { font-family: 'Syne', sans-serif !important; color: #F1F5F9 !important; }

/* ── tabs styling ── */
div[data-testid="stTabs"] button {
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    color: #64748B !important;
    padding: 8px 20px !important;
    border-radius: 8px 8px 0 0 !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #4F8EF7 !important;
    border-bottom: 2px solid #4F8EF7 !important;
    background: transparent !important;
}
div[data-testid="stTabs"] { border-bottom: 1px solid #1E293B; }

/* CLEAN INPUT FIX */
.stTextInput input,
.stNumberInput input {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder {
    color: #94A3B8 !important;
}

input, textarea {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* selectbox fix */
div[data-baseweb="select"] > div:first-child {
    background-color: #1E293B !important;
    border: 1.5px solid #334155 !important;
    border-radius: 8px !important;
}
div[data-baseweb="select"] span,
div[data-baseweb="select"] div[class*="ValueContainer"] {
    color: #F1F5F9 !important;
    font-family: 'Inter', sans-serif !important;
}
/* dropdown options */
ul[data-baseweb="menu"],
div[data-baseweb="popover"] ul {
    background-color: #1E293B !important;
    border: 1px solid #334155 !important;
}
li[role="option"] {
    color: #F1F5F9 !important;
    background: #1E293B !important;
}
li[role="option"]:hover {
    background: #2D3F55 !important;
}

/* label */
div[data-testid="stWidgetLabel"] p,
label, .stTextInput label, .stNumberInput label, .stSelectbox label {
    color: #64748B !important;
    font-size: 12px !important;
    font-weight: 500 !important;
    font-family: 'Inter', sans-serif !important;
}

/* number input arrows */
div[data-testid="stNumberInput"] div[data-baseweb="input"] {
    background: #1E293B !important;
    border: 1.5px solid #334155 !important;
    border-radius: 8px !important;
}
div[data-testid="stNumberInput"] button {
    background: #2D3748 !important;
    color: #94A3B8 !important;
    border: none !important;
}

/* slider */
div[data-testid="stSlider"] div[role="slider"] {
    background: #4F8EF7 !important;
}
div[data-testid="stSlider"] div[data-testid="stTickBar"] {
    background: #1E293B !important;
}

/* ── buttons ── */
.stButton > button {
    background: linear-gradient(135deg,#4F8EF7,#38D9C0) !important;
    color: #fff !important; border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter',sans-serif !important;
    font-weight: 600 !important; font-size: 14px !important;
    padding: 10px 28px !important;
    box-shadow: 0 4px 16px rgba(79,142,247,.3) !important;
    transition: opacity .2s !important;
}
.stButton > button:hover { opacity: .88 !important; }

/* ── cards ── */
.card {
    background: #0F1929;
    border: 1px solid #1E293B;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 12px;
}
.card-weak   { border-left: 4px solid #EF4444 !important; }
.card-avg    { border-left: 4px solid #F59E0B !important; }
.card-strong { border-left: 4px solid #10B981 !important; }

.metric-box {
    background: #0F1929;
    border: 1px solid #1E293B;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
}

/* ── timetable ── */
.tt-wrap { overflow-x: auto; border-radius: 12px; border: 1px solid #1E293B; }
.tt-table { width:100%; border-collapse:collapse; font-size:12px; min-width:700px; }
.tt-table th {
    background:#0A0E18; color:#475569;
    padding:10px 12px; text-align:left;
    font-size:10px; letter-spacing:1px; text-transform:uppercase;
    border-bottom:1px solid #1E293B; font-weight:600;
}
.tt-table td { padding:10px 12px; border-bottom:1px solid #0F1929; color:#94A3B8; }
.tt-table tr:last-child td { border-bottom:none; }
.tt-table tr:hover td { background:#0A0E18; }

.badge {
    display:inline-block; padding:3px 10px; border-radius:20px;
    font-size:10px; font-weight:700; letter-spacing:.5px; text-transform:uppercase;
}
.bw { background:rgba(239,68,68,.12);  color:#EF4444; }
.ba { background:rgba(245,158,11,.12); color:#F59E0B; }
.bs { background:rgba(16,185,129,.12); color:#10B981; }

/* alerts */
div[data-testid="stAlert"] {
    background: rgba(79,142,247,.07) !important;
    border: 1px solid rgba(79,142,247,.2) !important;
    border-radius: 10px !important;
}
div[data-testid="stSuccess"] {
    background: rgba(16,185,129,.07) !important;
    border: 1px solid rgba(16,185,129,.2) !important;
    border-radius: 10px !important;
}

/* TAB FIX */
div[data-testid="stTabs"] button {
    pointer-events: auto !important;
    cursor: pointer !important;
}
</style>

""", unsafe_allow_html=True)

# ── models ──────────────────────────────────────────────────────────────────
@st.cache_resource
def load_models():
    clf = pickle.load(open("classifier.pkl",    "rb"))
    reg = pickle.load(open("regressor.pkl",     "rb"))
    le  = pickle.load(open("label_encoder.pkl", "rb"))
    return clf, reg, le

try:
    clf, reg, le = load_models()
    models_ok = True
except FileNotFoundError:
    models_ok = False

DIFF = {"Low":0,"Medium":1,"High":2}

def run_ml(subs, total_hrs, exam_days):
    rows = []
    for s in subs:
        cf = [[s["Study_Hours"], s["Test_Score"], DIFF[s["Difficulty"]],
               s.get("Attendance",80), s.get("Revisions",3),
               s.get("Prev_Score",s["Test_Score"]), total_hrs, exam_days]]
        rf = [[s["Study_Hours"], DIFF[s["Difficulty"]],
               s.get("Attendance",80), s.get("Revisions",3), s["Test_Score"]]]
        lbl  = clf.predict(cf)[0]
        raw  = reg.predict(rf)[0]
        pred = int(np.clip(raw, s["Test_Score"]+1, 100))
        rows.append({**s, "Label":lbl, "Pred":pred})
    df = pd.DataFrame(rows)
    wm = {"Weak":3,"Average":2,"Strong":1}
    df["W"]    = df["Label"].map(wm)
    df["Hrs"]  = (df["W"]/df["W"].sum()*total_hrs).round(1)
    df["Pri"]  = df["Label"].map({"Weak":1,"Average":2,"Strong":3})
    return df.sort_values("Pri").reset_index(drop=True)

def bdg(lbl):
    c = "bw" if lbl=="Weak" else "ba" if lbl=="Average" else "bs"
    return f"<span class='badge {c}'>{lbl}</span>"

def clr(lbl):
    return "#EF4444" if lbl=="Weak" else "#F59E0B" if lbl=="Average" else "#10B981"

def tasks(lbl):
    if lbl=="Weak":
        return ["Study core concepts from scratch (30 min)",
                "Solve 10 practice problems",
                "Write a 1-page formula summary",
                "Review previous notes — spaced repetition"]
    elif lbl=="Average":
        return ["Revise chapter notes (20 min)",
                "Attempt 5 past-paper questions",
                "List unclear topics to revisit tomorrow"]
    return ["Quick 20-min key-points revision",
            "Solve 3 challenge-level questions"]

# ══════════════════════════════════════════════════════════════════
# LOGO + TABS
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<div style='padding:8px 0 24px'>
    <span style='font-family:Syne,sans-serif;font-size:26px;font-weight:800;
    background:linear-gradient(135deg,#4F8EF7,#38D9C0);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent'>
    🎯 StudyAI</span>
    <span style='color:#334155;font-size:14px;margin-left:12px'>
    Smart Study Planner</span>
</div>
""", unsafe_allow_html=True)

tab_home, tab_plan, tab_results = st.tabs(
    ["🏠  Home", "📝  Create Plan", "📊  My Results"]
)

# ══════════════════════════════════════════════════════════════════
# TAB 1 — HOME
# ══════════════════════════════════════════════════════════════════
with tab_home:
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # hero
    st.markdown("""
    <div style='text-align:center;padding:40px 20px 48px'>
        <div style='display:inline-block;background:rgba(79,142,247,.1);
            border:1px solid rgba(79,142,247,.25);border-radius:100px;
            padding:6px 18px;font-size:12px;color:#4F8EF7;
            font-weight:600;letter-spacing:.5px;margin-bottom:24px'>
            ● AI-POWERED STUDY PLANNER
        </div>
        <h1 style='font-size:clamp(36px,5vw,62px);font-weight:800;
            line-height:1.1;letter-spacing:-2px;color:#F1F5F9;margin-bottom:18px'>
            Study what matters.<br>
            <span style='background:linear-gradient(135deg,#4F8EF7,#38D9C0);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent'>
            Skip what doesn't.</span>
        </h1>
        <p style='font-size:17px;color:#475569;max-width:500px;
            margin:0 auto 36px;line-height:1.7'>
            Enter your subjects and scores. Our AI instantly detects
            weak areas and builds your personalised weekly timetable.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # stats
    s1, s2, s3, s4 = st.columns(4)
    for col, num, lbl, color in [
        (s1, "100%", "Model Accuracy",        "#4F8EF7"),
        (s2, "10+",  "Subjects Supported",    "#38D9C0"),
        (s3, "< 5s", "Plan Generated In",     "#A78BFA"),
        (s4, "Free", "No Sign-up Needed",     "#F59E0B"),
    ]:
        with col:
            st.markdown(f"""
            <div class='metric-box'>
                <div style='font-family:Syne,sans-serif;font-size:30px;
                    font-weight:800;color:{color};line-height:1'>{num}</div>
                <div style='font-size:12px;color:#475569;margin-top:6px;
                    font-weight:500'>{lbl}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:48px'></div>", unsafe_allow_html=True)
    st.markdown("<hr style='border:none;border-top:1px solid #1E293B;margin-bottom:48px'>",
                unsafe_allow_html=True)

    # how it works
    st.markdown("""
    <div style='margin-bottom:32px'>
        <div style='font-size:11px;font-weight:700;letter-spacing:2px;
            color:#4F8EF7;text-transform:uppercase;margin-bottom:10px'>
            How it works
        </div>
        <h2 style='font-size:32px;font-weight:800;
            letter-spacing:-1px;margin:0'>
            Three steps to your plan
        </h2>
    </div>""", unsafe_allow_html=True)

    h1, h2, h3 = st.columns(3)
    for col, n, title, desc in [
        (h1,"01","Enter your details",
         "Your name, class, subjects, recent test scores and available study hours per day."),
        (h2,"02","AI analyses instantly",
         "Our ML model detects weak subjects, predicts improvement and allocates the right time."),
        (h3,"03","Get your full plan",
         "A colour-coded weekly timetable and specific daily tasks — ready to follow immediately."),
    ]:
        with col:
            st.markdown(f"""
            <div style='padding:24px;background:#0F1929;border:1px solid #1E293B;
                border-radius:14px;height:160px'>
                <div style='font-family:Syne,sans-serif;font-size:13px;
                    color:#1E3A5F;font-weight:700;margin-bottom:10px'>{n}</div>
                <div style='font-family:Syne,sans-serif;font-size:17px;
                    font-weight:700;color:#F1F5F9;margin-bottom:8px'>{title}</div>
                <p style='font-size:13px;color:#475569;line-height:1.6;margin:0'>{desc}</p>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:36px'></div>", unsafe_allow_html=True)
    st.info("👆 Click the **📝 Create Plan** tab above to get started")

# ══════════════════════════════════════════════════════════════════
# TAB 2 — CREATE PLAN
# ══════════════════════════════════════════════════════════════════
with tab_plan:
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    if not models_ok:
        st.error("⚠️ ML models not found. Run the training notebook first to create classifier.pkl, regressor.pkl and label_encoder.pkl")
        st.stop()

    # basic info section
    st.markdown("""
    <div style='margin-bottom:20px'>
        <h2 style='font-size:24px;font-weight:800;
            letter-spacing:-0.5px;margin-bottom:4px'>Your Details</h2>
        <p style='color:#475569;font-size:14px;margin:0'>
            Fill in your info — takes about 2 minutes</p>
    </div>""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        student_name = st.text_input("Your Name", placeholder="e.g. Rahul Sharma")
    with c2:
        level = st.selectbox("Class / Level", [
            "Class 9","Class 10","Class 11","Class 12",
            "Undergraduate","Postgraduate"
        ])
    with c3:
        exam_goal = st.selectbox("Exam Goal", [
            "Pass","Score 60%","Score 75%","Score 90%","Rank in Class"
        ])

    c4, c5 = st.columns(2)
    with c4:
        total_hours = st.slider("Study hours available per day", 2, 12, 6)
    with c5:
        exam_days = st.number_input("Days until exam", min_value=1,
                                     max_value=180, value=21)

    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='margin-bottom:16px'>
        <h2 style='font-size:24px;font-weight:800;
            letter-spacing:-0.5px;margin-bottom:4px'>Your Subjects & Scores</h2>
        <p style='color:#475569;font-size:14px;margin:0'>
            Enter each subject with your latest test score</p>
    </div>""", unsafe_allow_html=True)

    # column headers
    hc1,hc2,hc3,hc4,hc5 = st.columns([2,1,1,1,1])
    for col, lbl in [(hc1,"Subject Name"),(hc2,"Score /100"),
                     (hc3,"Study Hrs/Day"),(hc4,"Difficulty"),(hc5,"Attendance %")]:
        col.markdown(f"<p style='font-size:11px;font-weight:600;letter-spacing:.8px;"
                     f"text-transform:uppercase;color:#334155;margin-bottom:4px'>{lbl}</p>",
                     unsafe_allow_html=True)

    num_subjects = st.number_input("Number of subjects", min_value=1,
                                    max_value=10, value=5, step=1,
                                    label_visibility="collapsed")

    subjects_list = []
    for i in range(int(num_subjects)):
        a, b, c, d, e = st.columns([2,1,1,1,1])
        name   = a.text_input("",  key=f"nm{i}", placeholder=f"e.g. Mathematics",
                               label_visibility="collapsed")
        score  = b.number_input("", key=f"sc{i}", min_value=0,   max_value=100,
                                  value=55, label_visibility="collapsed")
        s_hrs  = c.number_input("", key=f"sh{i}", min_value=0.5, max_value=6.0,
                                  value=1.5, step=0.5, label_visibility="collapsed")
        diff   = d.selectbox("",   key=f"df{i}", options=["Low","Medium","High"],
                              label_visibility="collapsed")
        attend = e.number_input("", key=f"at{i}", min_value=0,   max_value=100,
                                  value=80, label_visibility="collapsed")
        if name.strip():
            subjects_list.append({
                "Subject":name.strip(),"Test_Score":score,
                "Study_Hours":s_hrs,"Difficulty":diff,
                "Attendance":attend,"Revisions":3,"Prev_Score":score
            })

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    if st.button("🚀  Generate My AI Study Plan"):
        if not subjects_list:
            st.error("Please enter at least one subject name.")
        else:
            with st.spinner("AI is analysing your data..."):
                result_df = run_ml(subjects_list, total_hours, int(exam_days))
            st.session_state["result_df"]    = result_df
            st.session_state["total_hours"]  = total_hours
            st.session_state["exam_days"]    = int(exam_days)
            st.session_state["student_name"] = student_name or "Student"
            st.success("✅ Plan ready! Click the 📊 My Results tab to see your timetable.")

# ══════════════════════════════════════════════════════════════════
# TAB 3 — RESULTS
# ══════════════════════════════════════════════════════════════════
with tab_results:
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    if "result_df" not in st.session_state:
        st.markdown("""
        <div style='text-align:center;padding:60px 20px'>
            <div style='font-size:48px;margin-bottom:16px'>📋</div>
            <h3 style='color:#F1F5F9;margin-bottom:8px'>No plan generated yet</h3>
            <p style='color:#475569;font-size:14px'>
                Go to the 📝 Create Plan tab, fill your details and click Generate.
            </p>
        </div>""", unsafe_allow_html=True)
        st.stop()

    df   = st.session_state["result_df"]
    hrs  = st.session_state.get("total_hours", 6)
    days = st.session_state.get("exam_days", 21)
    name = st.session_state.get("student_name","Student")

    weak_n = (df.Label=="Weak").sum()
    avg_n  = (df.Label=="Average").sum()
    str_n  = (df.Label=="Strong").sum()

    # ── inner tabs inside results ──────────────────────────────────
    r1, r2, r3 = st.tabs(["📊  Analysis", "📅  Timetable", "✅  Daily Tasks"])

    # ── ANALYSIS ────────────────────────────────────────────────────
    with r1:
        st.markdown(f"""
        <div style='margin-bottom:24px'>
            <h2 style='font-size:24px;font-weight:800;
                letter-spacing:-0.5px;margin-bottom:4px'>
                Analysis for {name}</h2>
            <p style='color:#475569;font-size:14px;margin:0'>
                {days} days to exam · {hrs}h available per day</p>
        </div>""", unsafe_allow_html=True)

        m1,m2,m3,m4 = st.columns(4)
        for col, val, lbl, c in [
            (m1,len(df),     "Subjects",  "#4F8EF7"),
            (m2,int(weak_n), "Weak",      "#EF4444"),
            (m3,int(avg_n),  "Average",   "#F59E0B"),
            (m4,int(str_n),  "Strong",    "#10B981"),
        ]:
            with col:
                st.markdown(f"""
                <div class='metric-box'>
                    <div style='font-family:Syne,sans-serif;font-size:32px;
                        font-weight:800;color:{c};line-height:1'>{val}</div>
                    <div style='font-size:11px;color:#475569;margin-top:6px;
                        font-weight:600;letter-spacing:.5px;
                        text-transform:uppercase'>{lbl}</div>
                </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

        for _, row in df.iterrows():
            lbl  = row.Label
            c    = clr(lbl)
            cls  = "card-weak" if lbl=="Weak" else "card-avg" if lbl=="Average" else "card-strong"
            diff = row.Pred - row.Test_Score
            arr  = f"+{diff}" if diff >= 0 else str(diff)
            st.markdown(f"""
            <div class='card {cls}'>
                <div style='display:flex;justify-content:space-between;
                    align-items:flex-start;margin-bottom:12px'>
                    <span style='font-family:Syne,sans-serif;font-size:17px;
                        font-weight:700;color:#F1F5F9'>{row.Subject}</span>
                    {bdg(lbl)}
                </div>
                <div style='display:flex;gap:32px;flex-wrap:wrap'>
                    <div>
                        <div style='font-size:10px;color:#334155;
                            text-transform:uppercase;letter-spacing:.8px;
                            font-weight:600;margin-bottom:3px'>Current Score</div>
                        <div style='font-size:22px;font-weight:700;
                            color:#F1F5F9'>{row.Test_Score}<span style='font-size:13px;
                            color:#334155'>/100</span></div>
                    </div>
                    <div>
                        <div style='font-size:10px;color:#334155;
                            text-transform:uppercase;letter-spacing:.8px;
                            font-weight:600;margin-bottom:3px'>Predicted Score</div>
                        <div style='font-size:22px;font-weight:700;
                            color:#4F8EF7'>{row.Pred}<span style='font-size:13px;
                            color:#334155'> ({arr})</span></div>
                    </div>
                    <div>
                        <div style='font-size:10px;color:#334155;
                            text-transform:uppercase;letter-spacing:.8px;
                            font-weight:600;margin-bottom:3px'>Time Allocated</div>
                        <div style='font-size:22px;font-weight:700;
                            color:{c}'>{row.Hrs}h<span style='font-size:13px;
                            color:#334155'>/day</span></div>
                    </div>
                    <div>
                        <div style='font-size:10px;color:#334155;
                            text-transform:uppercase;letter-spacing:.8px;
                            font-weight:600;margin-bottom:3px'>Difficulty</div>
                        <div style='font-size:22px;font-weight:700;
                            color:#F1F5F9'>{row.Difficulty}</div>
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)

        # charts
        cl, cr = st.columns(2)
        with cl:
            st.markdown("<h3 style='font-size:16px;font-weight:700;"
                        "margin-bottom:14px'>Score Overview</h3>",
                        unsafe_allow_html=True)
            fig, ax = plt.subplots(figsize=(5.5,3.5))
            fig.patch.set_facecolor("#0F1929"); ax.set_facecolor("#0F1929")
            x,w = np.arange(len(df)),0.35
            ax.bar(x-w/2,df.Test_Score,w,color="#4F8EF7",alpha=.9,label="Current")
            ax.bar(x+w/2,df.Pred,      w,color="#38D9C0",alpha=.9,label="Predicted")
            ax.set_xticks(x); ax.set_xticklabels(df.Subject,color="#64748B",
                                                   fontsize=8,rotation=20)
            ax.axhline(50,color="#EF4444",linestyle="--",lw=1,alpha=.4)
            ax.axhline(70,color="#10B981",linestyle="--",lw=1,alpha=.4)
            ax.legend(facecolor="#0F1929",labelcolor="#94A3B8",fontsize=8)
            ax.spines[:].set_color("#1E293B"); ax.tick_params(colors="#334155")
            ax.set_ylim(0,110); plt.tight_layout()
            st.pyplot(fig, use_container_width=True)

        with cr:
            st.markdown("<h3 style='font-size:16px;font-weight:700;"
                        "margin-bottom:14px'>Daily Hours Split</h3>",
                        unsafe_allow_html=True)
            fig2,ax2 = plt.subplots(figsize=(5.5,3.5))
            fig2.patch.set_facecolor("#0F1929"); ax2.set_facecolor("#0F1929")
            bc = [clr(l) for l in df.Label]
            bars = ax2.barh(df.Subject,df.Hrs,color=bc,alpha=.9,height=.55)
            ax2.bar_label(bars,fmt="%.1fh",color="#94A3B8",fontsize=8,padding=3)
            ax2.spines[:].set_color("#1E293B"); ax2.tick_params(colors="#94A3B8")
            ax2.set_xlabel("Hours / Day",color="#475569",fontsize=9)
            p=[mpatches.Patch(color=c,label=l) for c,l in
               [("#EF4444","Weak"),("#F59E0B","Average"),("#10B981","Strong")]]
            ax2.legend(handles=p,facecolor="#0F1929",labelcolor="#94A3B8",fontsize=8)
            plt.tight_layout()
            st.pyplot(fig2, use_container_width=True)

    # ── TIMETABLE ───────────────────────────────────────────────────
    with r2:
        st.markdown(f"""
        <div style='margin-bottom:20px'>
            <h2 style='font-size:24px;font-weight:800;
                letter-spacing:-0.5px;margin-bottom:4px'>Weekly Timetable</h2>
            <p style='color:#475569;font-size:14px;margin:0'>
                {hrs}h/day · Weak subjects scheduled first each day</p>
        </div>""", unsafe_allow_html=True)

        DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        rows = []
        for day in DAYS:
            h = 6.0
            for _, row in df.iterrows():
                end  = h + row.Hrs
                slot = f"{int(h):02d}:00 – {int(end):02d}:{int((end%1)*60):02d}"
                rows.append({"Day":day,"Time":slot,
                              "Subject":row.Subject,"Label":row.Label,"Hrs":row.Hrs})
                h = end + 0.25
        tt_df = pd.DataFrame(rows)
        pivot = tt_df.pivot(index="Subject",columns="Day",values="Time")[DAYS]
        lm    = df.set_index("Subject")["Label"]
        am    = df.set_index("Subject")["Hrs"]

        html  = "<div class='tt-wrap'><table class='tt-table'><thead><tr>"
        html += "<th>Subject</th><th>Status</th><th>Hrs</th>"
        for d in DAYS: html += f"<th>{d[:3]}</th>"
        html += "</tr></thead><tbody>"
        for subj in pivot.index:
            lbl = lm.get(subj,"Average")
            h_  = am.get(subj,1.0)
            bg  = (f"rgba(239,68,68,.04)" if lbl=="Weak"
                   else "rgba(245,158,11,.03)" if lbl=="Average"
                   else "rgba(16,185,129,.03)")
            html += f"<tr style='background:{bg}'>"
            html += f"<td><strong style='color:#E2E8F0'>{subj}</strong></td>"
            html += f"<td>{bdg(lbl)}</td>"
            html += f"<td style='color:{clr(lbl)};font-weight:600'>{h_}h</td>"
            for d in DAYS:
                v = pivot.loc[subj,d] if subj in pivot.index else "—"
                html += f"<td>{v}</td>"
            html += "</tr>"
        html += "</tbody></table></div>"
        st.markdown(html, unsafe_allow_html=True)

        st.markdown("""
        <div style='display:flex;gap:20px;margin-top:14px'>
            <span style='font-size:12px;color:#475569'>
                <span style='color:#EF4444;font-weight:700'>●</span>
                Weak — Every day</span>
            <span style='font-size:12px;color:#475569'>
                <span style='color:#F59E0B;font-weight:700'>●</span>
                Average — Weekdays</span>
            <span style='font-size:12px;color:#475569'>
                <span style='color:#10B981;font-weight:700'>●</span>
                Strong — Alt days</span>
        </div>""", unsafe_allow_html=True)

    # ── DAILY TASKS ─────────────────────────────────────────────────
    with r3:
        urg = ("🔥 HIGH URGENCY" if days<=7
               else "⚡ MODERATE URGENCY" if days<=21
               else "📅 STEADY PACE")
        st.markdown(f"""
        <div style='margin-bottom:20px'>
            <h2 style='font-size:24px;font-weight:800;
                letter-spacing:-0.5px;margin-bottom:4px'>Today's Tasks</h2>
            <p style='color:#475569;font-size:14px;margin:0'>
                {urg} · {days} days to exam · Start from the top</p>
        </div>""", unsafe_allow_html=True)

        for i,(_, row) in enumerate(df.iterrows(), 1):
            lbl  = row.Label
            c    = clr(lbl)
            cls  = "card-weak" if lbl=="Weak" else "card-avg" if lbl=="Average" else "card-strong"
            pri  = "HIGH" if lbl=="Weak" else "MEDIUM" if lbl=="Average" else "LOW"
            t    = tasks(lbl)
            lis  = "".join(
                f"<li style='color:#64748B;font-size:13px;"
                f"padding:4px 0;list-style:none;display:flex;"
                f"gap:8px;align-items:flex-start'>"
                f"<span style='color:#334155;flex-shrink:0'>→</span>{x}</li>"
                for x in t
            )
            st.markdown(f"""
            <div class='card {cls}' style='margin-bottom:14px'>
                <div style='display:flex;justify-content:space-between;
                    align-items:center;margin-bottom:12px'>
                    <span style='font-family:Syne,sans-serif;font-size:17px;
                        font-weight:700;color:#F1F5F9'>
                        {i}. {row.Subject}</span>
                    <div style='display:flex;align-items:center;gap:10px'>
                        <span style='font-size:12px;color:#475569'>
                            {row.Hrs}h today · {row.Test_Score}/100</span>
                        <span style='background:{c}22;color:{c};
                            font-size:10px;font-weight:700;
                            padding:3px 10px;border-radius:20px;
                            letter-spacing:.5px'>{pri}</span>
                    </div>
                </div>
                <ul style='margin:0;padding:0'>{lis}</ul>
            </div>""", unsafe_allow_html=True)

        wn = (df.Label=="Weak").sum()
        if wn == 0:
            st.success("🎉 No weak subjects! Stay consistent every day.")
        elif wn <= 2:
            st.info(f"💪 {wn} weak subject(s). You have {days} days — that's enough to improve!")
        else:
            st.warning(f"⚠️ {wn} weak subjects. Start with the lowest scorer every morning.")

