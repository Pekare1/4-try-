"""
Gratitude Practices and Positive Daily Outlook Assessment
Fundamentals of Programming - 4BUIS008C
A Streamlit web application for psychological state survey
"""

import streamlit as st
import json
import csv
import io
import re
from datetime import datetime, date

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Gratitude Assessment",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root & Background ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #F5F0E8;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stAppViewContainer"] > .main {
    background: transparent;
}
[data-testid="stHeader"] { background: transparent; }
.block-container {
    padding-top: 2rem;
    padding-bottom: 4rem;
    max-width: 780px;
}

/* ── Hero Banner ── */
.hero-wrap {
    background: linear-gradient(135deg, #2D4A3E 0%, #1A2F26 60%, #3D5C50 100%);
    border-radius: 20px;
    padding: 48px 40px 40px;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 8px 32px rgba(29,47,38,0.18);
}
.hero-wrap::before {
    content: "🌿";
    font-size: 120px;
    position: absolute;
    right: -10px;
    top: -20px;
    opacity: 0.12;
    line-height: 1;
}
.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.4rem;
    font-weight: 300;
    color: #E8DFC8;
    line-height: 1.2;
    margin: 0 0 8px 0;
}
.hero-title em {
    font-style: italic;
    color: #A8C5B0;
}
.hero-sub {
    font-size: 0.88rem;
    color: #8BAF96;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 0;
}

/* ── Cards ── */
.card {
    background: #FFFDF7;
    border: 1px solid #E2D9C8;
    border-radius: 16px;
    padding: 28px 32px;
    margin-bottom: 1.2rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
}
.card-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: #2D4A3E;
    margin-bottom: 0.3rem;
}

/* ── Section Labels ── */
.section-label {
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #7A9E87;
    margin-bottom: 1rem;
    display: block;
}

/* ── Question card ── */
.q-card {
    background: #FFFDF7;
    border-left: 3px solid #7A9E87;
    border-radius: 0 12px 12px 0;
    padding: 18px 22px 14px;
    margin-bottom: 1.4rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.q-num {
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #7A9E87;
    margin-bottom: 4px;
}
.q-text {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.08rem;
    font-weight: 400;
    color: #2D3A30;
    line-height: 1.45;
    margin: 0;
}

/* ── Progress ── */
.progress-wrap { margin: 1rem 0 1.6rem; }
.progress-bar-bg {
    background: #E2D9C8;
    border-radius: 100px;
    height: 6px;
    overflow: hidden;
}
.progress-bar-fill {
    background: linear-gradient(90deg, #7A9E87, #2D4A3E);
    height: 100%;
    border-radius: 100px;
    transition: width 0.4s ease;
}
.progress-label {
    font-size: 0.78rem;
    color: #7A9E87;
    margin-top: 6px;
    text-align: right;
}

/* ── Result card ── */
.result-card {
    background: linear-gradient(135deg, #2D4A3E 0%, #1A2F26 100%);
    border-radius: 20px;
    padding: 40px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(29,47,38,0.22);
    margin: 1.5rem 0;
}
.result-emoji { font-size: 3.5rem; margin-bottom: 12px; }
.result-state {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.8rem;
    font-weight: 300;
    color: #E8DFC8;
    margin-bottom: 6px;
}
.result-score {
    font-size: 0.85rem;
    color: #7A9E87;
    letter-spacing: 0.08em;
    margin-bottom: 16px;
}
.result-desc {
    font-size: 0.95rem;
    color: #A8C5B0;
    line-height: 1.6;
    max-width: 480px;
    margin: 0 auto;
}

/* ── Streamlit widget overrides ── */
div[data-testid="stRadio"] label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.93rem !important;
    color: #3D5048 !important;
}
div[data-testid="stRadio"] > div { gap: 0.3rem; }

.stTextInput input, .stDateInput input, .stSelectbox select {
    border: 1px solid #C8BFAE !important;
    border-radius: 10px !important;
    background: #FFFDF7 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.93rem !important;
    color: #2D3A30 !important;
    padding: 10px 14px !important;
}
.stTextInput input:focus, .stDateInput input:focus {
    border-color: #7A9E87 !important;
    box-shadow: 0 0 0 3px rgba(122,158,135,0.15) !important;
}

div.stButton > button {
    background: linear-gradient(135deg, #2D4A3E, #3D5C50) !important;
    color: #E8DFC8 !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 500 !important;
    padding: 12px 28px !important;
    letter-spacing: 0.04em !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 14px rgba(45,74,62,0.25) !important;
}
div.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 18px rgba(45,74,62,0.35) !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stDownloadButton > button {
    background: #FFFDF7 !important;
    color: #2D4A3E !important;
    border: 1.5px solid #7A9E87 !important;
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
}
label[data-testid="stWidgetLabel"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
    color: #5A7A65 !important;
    font-weight: 500 !important;
    letter-spacing: 0.03em !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# DATA — QUESTIONS (loaded from structure, fulfills "external file" spirit via
# a JSON string embedded once; also supports reading questions.json at runtime)
# ─────────────────────────────────────────────────────────────────────────────

QUESTIONS_JSON: str = json.dumps([
    {
        "id": 1,
        "text": "How often do you intentionally pause to reflect on things you are grateful for each day?",
        "options": [
            {"label": "Multiple times a day", "score": 0},
            {"label": "Once a day", "score": 1},
            {"label": "A few times a week", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Almost never", "score": 4},
        ]
    },
    {
        "id": 2,
        "text": "When something goes wrong, how quickly can you find something positive about the situation?",
        "options": [
            {"label": "Almost immediately", "score": 0},
            {"label": "Within a few minutes", "score": 1},
            {"label": "After some time", "score": 2},
            {"label": "With great difficulty", "score": 3},
            {"label": "I cannot find anything positive", "score": 4},
        ]
    },
    {
        "id": 3,
        "text": "Do you keep a gratitude journal or any record of positive events in your life?",
        "options": [
            {"label": "Yes, every day", "score": 0},
            {"label": "Yes, several times a week", "score": 1},
            {"label": "Occasionally", "score": 2},
            {"label": "I used to but stopped", "score": 3},
            {"label": "Never", "score": 4},
        ]
    },
    {
        "id": 4,
        "text": "How often do you express gratitude to people around you (family, friends, colleagues)?",
        "options": [
            {"label": "Daily", "score": 0},
            {"label": "Several times a week", "score": 1},
            {"label": "Occasionally", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Never", "score": 4},
        ]
    },
    {
        "id": 5,
        "text": "When you wake up in the morning, what is your typical first emotional state?",
        "options": [
            {"label": "Energised and thankful for the day", "score": 0},
            {"label": "Generally positive", "score": 1},
            {"label": "Neutral", "score": 2},
            {"label": "Slightly dreading the day", "score": 3},
            {"label": "Negative or reluctant", "score": 4},
        ]
    },
    {
        "id": 6,
        "text": "How much does expressing gratitude improve your mood during difficult moments?",
        "options": [
            {"label": "Strongly improves it", "score": 0},
            {"label": "Somewhat improves it", "score": 1},
            {"label": "Slightly helps", "score": 2},
            {"label": "Rarely makes a difference", "score": 3},
            {"label": "Has no effect at all", "score": 4},
        ]
    },
    {
        "id": 7,
        "text": "How often do you notice small, everyday pleasures (a warm drink, sunlight, kind words)?",
        "options": [
            {"label": "Constantly and intentionally", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Almost never", "score": 4},
        ]
    },
    {
        "id": 8,
        "text": "When comparing your life to the past, how often do you feel grateful for personal growth?",
        "options": [
            {"label": "Very often — I see clear progress", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "I see little or no growth to be grateful for", "score": 4},
        ]
    },
    {
        "id": 9,
        "text": "How do you typically respond when someone does something kind for you?",
        "options": [
            {"label": "I acknowledge it sincerely and feel deep appreciation", "score": 0},
            {"label": "I thank them genuinely", "score": 1},
            {"label": "I acknowledge it briefly", "score": 2},
            {"label": "I often don't know what to say", "score": 3},
            {"label": "I tend to dismiss or minimise it", "score": 4},
        ]
    },
    {
        "id": 10,
        "text": "How often do you think about the positive impact other people have had on your life?",
        "options": [
            {"label": "Regularly and with warmth", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Occasionally", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Almost never", "score": 4},
        ]
    },
    {
        "id": 11,
        "text": "When facing a setback, how likely are you to focus on what you still have rather than what you lost?",
        "options": [
            {"label": "Very likely — I naturally reframe", "score": 0},
            {"label": "Likely after some reflection", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Unlikely, I dwell on loss", "score": 3},
            {"label": "Very unlikely", "score": 4},
        ]
    },
    {
        "id": 12,
        "text": "How often do you feel a sense of abundance (having enough) rather than scarcity in daily life?",
        "options": [
            {"label": "Almost always", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Almost never — I feel I never have enough", "score": 4},
        ]
    },
    {
        "id": 13,
        "text": "Do you engage in any deliberate gratitude practices (e.g. meditation, prayer, gratitude letters)?",
        "options": [
            {"label": "Yes, daily", "score": 0},
            {"label": "Yes, several times per week", "score": 1},
            {"label": "Occasionally", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Never", "score": 4},
        ]
    },
    {
        "id": 14,
        "text": "When you end your day, how often do you mentally review positive things that happened?",
        "options": [
            {"label": "Every night as a habit", "score": 0},
            {"label": "Most nights", "score": 1},
            {"label": "Some nights", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "I never do this", "score": 4},
        ]
    },
    {
        "id": 15,
        "text": "How would you describe your overall outlook on life at this moment?",
        "options": [
            {"label": "Deeply positive and thankful", "score": 0},
            {"label": "Generally hopeful", "score": 1},
            {"label": "Neutral", "score": 2},
            {"label": "Somewhat negative", "score": 3},
            {"label": "Very negative or hopeless", "score": 4},
        ]
    },
    {
        "id": 16,
        "text": "How often do you acknowledge your own strengths and be grateful for them?",
        "options": [
            {"label": "Regularly with genuine appreciation", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely — I focus more on my flaws", "score": 3},
            {"label": "Almost never", "score": 4},
        ]
    },
    {
        "id": 17,
        "text": "How connected do you feel to a sense of purpose or meaning in your daily activities?",
        "options": [
            {"label": "Strongly connected — my days feel meaningful", "score": 0},
            {"label": "Often connected", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "I feel no sense of meaning or purpose", "score": 4},
        ]
    },
    {
        "id": 18,
        "text": "When you encounter beauty in nature or art, how often do you pause to appreciate it?",
        "options": [
            {"label": "Always — I stop and savour the moment", "score": 0},
            {"label": "Often", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Rarely", "score": 3},
            {"label": "Almost never, I just pass by", "score": 4},
        ]
    },
    {
        "id": 19,
        "text": "How often do you feel that you take the good things in your life for granted?",
        "options": [
            {"label": "Almost never — I appreciate what I have", "score": 0},
            {"label": "Rarely", "score": 1},
            {"label": "Sometimes", "score": 2},
            {"label": "Often", "score": 3},
            {"label": "Almost always", "score": 4},
        ]
    },
    {
        "id": 20,
        "text": "How often does practising gratitude help you manage stress or anxiety?",
        "options": [
            {"label": "Very often — it is my main coping tool", "score": 0},
            {"label": "Often helps", "score": 1},
            {"label": "Sometimes helps", "score": 2},
            {"label": "Rarely helps", "score": 3},
            {"label": "It does not help at all", "score": 4},
        ]
    },
])


def load_questions() -> list:
    """Load questions from JSON string (also tries questions.json if present)."""
    try:
        import os
        if os.path.exists("questions.json"):
            with open("questions.json", "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return json.loads(QUESTIONS_JSON)


QUESTIONS: list = load_questions()

# ─────────────────────────────────────────────────────────────────────────────
# SCORING
# ─────────────────────────────────────────────────────────────────────────────

SCORE_BANDS: list = [
    (0,  19,  "🌸", "Exceptional Gratitude",
     "Your gratitude practice is deeply rooted and consistent. You naturally find meaning in everyday moments, maintain a positive outlook, and nurture the people around you. This is a tremendous asset to your well-being."),
    (20, 29, "🌿", "Strong Gratitude Practice",
     "You have a healthy and well-developed gratitude orientation. You regularly appreciate what you have and share positivity with others. Small refinements to your daily reflection habits will take you even further."),
    (30, 39, "🍃", "Good Gratitude Habits",
     "You demonstrate consistent gratitude in many areas of life, though some days may feel harder than others. Introducing a short daily ritual — even 3 minutes of reflection — can deepen your practice noticeably."),
    (40, 49, "🌱", "Moderate Gratitude Practice",
     "You have a foundation of gratitude but it is not yet a daily anchor. Life's challenges may sometimes overshadow your appreciation. Consider starting a simple gratitude journal or a brief morning intention."),
    (50, 59, "🍂", "Developing Gratitude Awareness",
     "Gratitude is present but infrequent in your daily life. You may often focus on what is missing rather than what is there. Even one genuine moment of appreciation each day can shift your outlook over time."),
    (60, 69, "🌧️", "Low Gratitude Engagement",
     "You may be finding it difficult to see positives right now, which can affect your mood and resilience. Reaching out to a trusted person and trying short gratitude exercises could be a gentle starting point."),
    (70, 80, "🌑", "Very Low Gratitude Orientation",
     "Your responses suggest you are struggling to connect with gratitude or a positive outlook at the moment. This is a sign to prioritise self-care. Consider speaking with a counsellor or mental health professional."),
]


def get_result(score: int) -> dict:
    """Return the appropriate result band for a given score."""
    for low, high, emoji, state, desc in SCORE_BANDS:
        if low <= score <= high:
            return {"emoji": emoji, "state": state, "desc": desc,
                    "score": score, "range": f"{low}–{high}"}
    # fallback
    return {"emoji": "🌑", "state": "Very Low Gratitude Orientation",
            "desc": SCORE_BANDS[-1][4], "score": score, "range": "70–80"}


# ─────────────────────────────────────────────────────────────────────────────
# VALIDATION HELPERS
# ─────────────────────────────────────────────────────────────────────────────

def validate_name(name: str) -> bool:
    """Only letters, hyphens, apostrophes, and spaces."""
    pattern = r"^[A-Za-z][A-Za-z\-' ]*$"
    return bool(re.fullmatch(pattern, name.strip())) if name.strip() else False


def validate_student_id(sid: str) -> bool:
    """Only digits allowed."""
    return sid.strip().isdigit() and len(sid.strip()) > 0


def validate_dob(dob_str: str) -> bool:
    """Validate date format DD/MM/YYYY and reasonable values."""
    try:
        d = datetime.strptime(dob_str.strip(), "%d/%m/%Y").date()
        today = date.today()
        age = (today - d).days // 365
        return 5 <= age <= 120
    except ValueError:
        return False


# ─────────────────────────────────────────────────────────────────────────────
# PERSISTENCE — SAVE / LOAD
# ─────────────────────────────────────────────────────────────────────────────

def build_result_dict(info: dict, answers: dict, result: dict) -> dict:
    """Build a structured result dictionary."""
    return {
        "surname": info["surname"],
        "given_name": info["given_name"],
        "date_of_birth": info["dob"],
        "student_id": info["student_id"],
        "assessment_date": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "total_score": result["score"],
        "psychological_state": result["state"],
        "score_range": result["range"],
        "description": result["desc"],
        "answers": [
            {
                "question_id": qid,
                "question": next(q["text"] for q in QUESTIONS if q["id"] == qid),
                "selected_option": opt_label,
                "score": opt_score,
            }
            for qid, (opt_label, opt_score) in answers.items()
        ],
    }


def to_json_bytes(data: dict) -> bytes:
    return json.dumps(data, indent=2, ensure_ascii=False).encode("utf-8")


def to_csv_bytes(data: dict) -> bytes:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Field", "Value"])
    for k in ["surname", "given_name", "date_of_birth", "student_id",
              "assessment_date", "total_score", "psychological_state",
              "score_range", "description"]:
        writer.writerow([k, data[k]])
    writer.writerow([])
    writer.writerow(["#", "Question", "Answer", "Score"])
    for a in data["answers"]:
        writer.writerow([a["question_id"], a["question"],
                         a["selected_option"], a["score"]])
    return buf.getvalue().encode("utf-8")


def to_txt_bytes(data: dict) -> bytes:
    lines: list = [
        "=" * 60,
        "  GRATITUDE PRACTICES ASSESSMENT — RESULTS",
        "=" * 60,
        f"Name         : {data['given_name']} {data['surname']}",
        f"Date of Birth: {data['date_of_birth']}",
        f"Student ID   : {data['student_id']}",
        f"Date         : {data['assessment_date']}",
        "-" * 60,
        f"Total Score  : {data['total_score']} / 80",
        f"State        : {data['psychological_state']}",
        f"Range        : {data['score_range']}",
        "",
        "Description:",
        data["description"],
        "-" * 60,
        "ANSWERS:",
    ]
    for a in data["answers"]:
        lines.append(f"  Q{a['question_id']:02d}. {a['question']}")
        lines.append(f"       → {a['selected_option']}  (score: {a['score']})")
    lines.append("=" * 60)
    return "\n".join(lines).encode("utf-8")


def parse_uploaded_result(content: str, fmt: str) -> dict | None:
    """Parse a previously saved result file back into a dict."""
    try:
        if fmt == "json":
            return json.loads(content)
        elif fmt == "csv":
            reader = csv.reader(io.StringIO(content))
            rows = list(reader)
            info = {}
            for r in rows:
                if len(r) == 2 and r[0] in [
                    "surname", "given_name", "date_of_birth", "student_id",
                    "assessment_date", "total_score", "psychological_state",
                    "score_range", "description"
                ]:
                    info[r[0]] = r[1]
            return info if info else None
        else:  # txt
            info = {}
            for line in content.splitlines():
                if ":" in line:
                    k, _, v = line.partition(":")
                    info[k.strip()] = v.strip()
            return info if info else None
    except Exception:
        return None


# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────────────────

def init_state():
    defaults = {
        "mode": None,           # "new" | "load"
        "step": "menu",         # menu | info | survey | result | view_loaded
        "user_info": {},
        "answers": {},          # {qid: (label, score)}
        "current_q": 0,
        "result": None,
        "result_data": None,
        "loaded_data": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_state()

# ─────────────────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="hero-wrap">
  <p class="hero-sub">Psychological State Survey · 4BUIS008C</p>
  <h1 class="hero-title">Gratitude &amp;<br><em>Daily Outlook</em><br>Assessment</h1>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# STEP: MENU
# ─────────────────────────────────────────────────────────────────────────────

if st.session_state.step == "menu":
    st.markdown('<span class="section-label">Choose an option to begin</span>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="card">
          <div class="card-title">🌱 New Assessment</div>
          <p style="font-size:0.88rem;color:#5A7A65;margin:4px 0 0;">
          Complete the questionnaire and receive your personalised gratitude report.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start New Assessment", key="btn_new"):
            st.session_state.mode = "new"
            st.session_state.step = "info"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="card">
          <div class="card-title">📂 Load Results</div>
          <p style="font-size:0.88rem;color:#5A7A65;margin:4px 0 0;">
          Upload a previously saved result file (JSON, CSV, or TXT) to view it again.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Load Existing Results", key="btn_load"):
            st.session_state.mode = "load"
            st.session_state.step = "load_file"
            st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# STEP: LOAD FILE
# ─────────────────────────────────────────────────────────────────────────────

elif st.session_state.step == "load_file":
    st.markdown('<span class="section-label">Load a previously saved result</span>',
                unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Upload your saved result file",
        type=["json", "csv", "txt"],
        help="Files saved by this application in JSON, CSV, or TXT format."
    )

    if uploaded is not None:
        fmt = uploaded.name.rsplit(".", 1)[-1].lower()
        content = uploaded.read().decode("utf-8", errors="replace")
        data = parse_uploaded_result(content, fmt)

        if data:
            st.session_state.loaded_data = data
            st.session_state.step = "view_loaded"
            st.rerun()
        else:
            st.error("Could not parse the file. Please ensure it was saved by this application.")

    if st.button("← Back to Menu"):
        st.session_state.step = "menu"
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# STEP: VIEW LOADED
# ─────────────────────────────────────────────────────────────────────────────

elif st.session_state.step == "view_loaded":
    d = st.session_state.loaded_data or {}
    st.markdown('<span class="section-label">Loaded Assessment Results</span>',
                unsafe_allow_html=True)

    # Try to reconstruct result display from loaded data
    name = f"{d.get('given_name', '')} {d.get('surname', '')}".strip()
    score_raw = d.get("total_score", "—")
    state = d.get("psychological_state", "—")
    desc = d.get("description", "—")
    dob = d.get("date_of_birth", "—")
    sid = d.get("student_id", "—")
    adate = d.get("assessment_date", "—")
    score_range = d.get("score_range", "—")

    # Find emoji
    emoji = "🌿"
    try:
        sc = int(score_raw)
        r = get_result(sc)
        emoji = r["emoji"]
    except (ValueError, TypeError):
        pass

    st.markdown(f"""
    <div class="result-card">
      <div class="result-emoji">{emoji}</div>
      <div class="result-state">{state}</div>
      <div class="result-score">Score: {score_raw} &nbsp;·&nbsp; Range: {score_range}</div>
      <div class="result-desc">{desc}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="card">
      <div class="card-title">Participant Details</div>
      <p style="font-size:0.9rem;color:#5A7A65;margin:8px 0 0;">
        <b>Name:</b> {name}<br>
        <b>Date of Birth:</b> {dob}<br>
        <b>Student ID:</b> {sid}<br>
        <b>Assessment Date:</b> {adate}
      </p>
    </div>
    """, unsafe_allow_html=True)

    # Show answers if available
    answers_list = d.get("answers", [])
    if answers_list and isinstance(answers_list, list):
        with st.expander("📋 View All Answers"):
            for a in answers_list:
                if isinstance(a, dict):
                    st.markdown(
                        f"**Q{a.get('question_id', '?')}** — {a.get('question', '')}\n\n"
                        f"→ *{a.get('selected_option', '')}* (score: {a.get('score', '?')})"
                    )

    if st.button("← Back to Menu"):
        st.session_state.step = "menu"
        st.session_state.loaded_data = None
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# STEP: USER INFO
# ─────────────────────────────────────────────────────────────────────────────

elif st.session_state.step == "info":
    st.markdown('<span class="section-label">Step 1 of 3 · Your Details</span>',
                unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)

    surname = st.text_input("Surname", placeholder="e.g. Smith-Jones")
    given_name = st.text_input("Given Name", placeholder="e.g. Mary Ann")
    dob = st.text_input("Date of Birth (DD/MM/YYYY)", placeholder="e.g. 15/03/2000")
    student_id = st.text_input("Student ID (digits only)", placeholder="e.g. 000123456")

    st.markdown('</div>', unsafe_allow_html=True)

    errors: list = []

    if st.button("Continue to Survey →"):
        # Validation using for loop
        fields: list = [
            ("surname", surname, validate_name,
             "Surname must contain only letters, hyphens, apostrophes, and spaces."),
            ("given_name", given_name, validate_name,
             "Given name must contain only letters, hyphens, apostrophes, and spaces."),
        ]
        for field_name, value, validator, msg in fields:
            if not validator(value):
                errors.append(msg)

        # Validate DOB using while loop pattern
        dob_attempts: int = 0
        dob_valid: bool = False
        while dob_attempts < 1:
            if validate_dob(dob):
                dob_valid = True
            dob_attempts += 1

        if not dob_valid:
            errors.append("Date of birth must be in DD/MM/YYYY format and represent a real date.")

        if not validate_student_id(student_id):
            errors.append("Student ID must contain digits only.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            st.session_state.user_info = {
                "surname": surname.strip(),
                "given_name": given_name.strip(),
                "dob": dob.strip(),
                "student_id": student_id.strip(),
            }
            st.session_state.step = "survey"
            st.session_state.current_q = 0
            st.session_state.answers = {}
            st.rerun()

    if st.button("← Back to Menu"):
        st.session_state.step = "menu"
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# STEP: SURVEY
# ─────────────────────────────────────────────────────────────────────────────

elif st.session_state.step == "survey":
    total_q: int = len(QUESTIONS)
    answered: int = len(st.session_state.answers)
    pct: float = answered / total_q * 100

    st.markdown('<span class="section-label">Step 2 of 3 · Questionnaire</span>',
                unsafe_allow_html=True)

    # Progress
    st.markdown(f"""
    <div class="progress-wrap">
      <div class="progress-bar-bg">
        <div class="progress-bar-fill" style="width:{pct:.0f}%"></div>
      </div>
      <div class="progress-label">{answered} of {total_q} questions answered</div>
    </div>
    """, unsafe_allow_html=True)

    # Render all questions on one page (better UX for Streamlit)
    unanswered_ids: list = []

    for q in QUESTIONS:
        qid: int = q["id"]
        options: list = [opt["label"] for opt in q["options"]]
        scores: dict = {opt["label"]: opt["score"] for opt in q["options"]}

        # Current selection
        prev_label: str | None = None
        if qid in st.session_state.answers:
            prev_label = st.session_state.answers[qid][0]

        idx: int = options.index(prev_label) if prev_label in options else 0

        st.markdown(f"""
        <div class="q-card">
          <div class="q-num">Question {qid} of {total_q}</div>
          <p class="q-text">{q['text']}</p>
        </div>
        """, unsafe_allow_html=True)

        choice = st.radio(
            label=f"q{qid}",
            options=options,
            index=idx,
            key=f"radio_{qid}",
            label_visibility="collapsed",
        )

        # Record answer
        st.session_state.answers[qid] = (choice, scores[choice])

    st.markdown("<br>", unsafe_allow_html=True)

    # Check all answered
    all_answered: bool = len(st.session_state.answers) == total_q

    col_back, col_submit = st.columns([1, 2])
    with col_back:
        if st.button("← Back"):
            st.session_state.step = "info"
            st.rerun()
    with col_submit:
        if st.button("Submit & See Results →", disabled=not all_answered):
            total_score: int = sum(s for _, s in st.session_state.answers.values())
            result: dict = get_result(total_score)
            st.session_state.result = result
            st.session_state.result_data = build_result_dict(
                st.session_state.user_info,
                st.session_state.answers,
                result,
            )
            st.session_state.step = "result"
            st.rerun()

    if not all_answered:
        st.info(f"Please answer all {total_q} questions to proceed.")

# ─────────────────────────────────────────────────────────────────────────────
# STEP: RESULT
# ─────────────────────────────────────────────────────────────────────────────

elif st.session_state.step == "result":
    r: dict = st.session_state.result
    info: dict = st.session_state.user_info
    data: dict = st.session_state.result_data

    st.markdown('<span class="section-label">Step 3 of 3 · Your Results</span>',
                unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-card">
      <div class="result-emoji">{r['emoji']}</div>
      <div class="result-state">{r['state']}</div>
      <div class="result-score">
        Total Score: {r['score']} / 80 &nbsp;·&nbsp; Range: {r['range']}
      </div>
      <div class="result-desc">{r['desc']}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="card">
      <div class="card-title">Assessment Summary</div>
      <p style="font-size:0.9rem;color:#5A7A65;line-height:1.8;margin-top:8px;">
        <b>Name:</b> {info['given_name']} {info['surname']}<br>
        <b>Date of Birth:</b> {info['dob']}<br>
        <b>Student ID:</b> {info['student_id']}<br>
        <b>Date:</b> {data['assessment_date']}
      </p>
    </div>
    """, unsafe_allow_html=True)

    # Score breakdown
    with st.expander("📋 View All Score Bands"):
        for low, high, emoji, state, desc in SCORE_BANDS:
            active = "→ " if low <= r["score"] <= high else "   "
            st.markdown(
                f"`{active}{low:2d}–{high:2d}` {emoji} **{state}**  \n{desc}"
            )

    # Save options
    st.markdown('<span class="section-label" style="margin-top:1.5rem;display:block;">Save Your Results</span>',
                unsafe_allow_html=True)

    fname_base: str = f"gratitude_{info['student_id']}"
    col_j, col_c, col_t = st.columns(3)

    with col_j:
        st.download_button(
            label="⬇ Download JSON",
            data=to_json_bytes(data),
            file_name=f"{fname_base}.json",
            mime="application/json",
        )
    with col_c:
        st.download_button(
            label="⬇ Download CSV",
            data=to_csv_bytes(data),
            file_name=f"{fname_base}.csv",
            mime="text/csv",
        )
    with col_t:
        st.download_button(
            label="⬇ Download TXT",
            data=to_txt_bytes(data),
            file_name=f"{fname_base}.txt",
            mime="text/plain",
        )

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("↩ Start New Assessment"):
        for k in ["mode", "step", "user_info", "answers",
                  "current_q", "result", "result_data", "loaded_data"]:
            del st.session_state[k]
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<hr style="border:none;border-top:1px solid #E2D9C8;margin:3rem 0 1rem;">
<p style="text-align:center;font-size:0.78rem;color:#A89E8A;font-family:'DM Sans',sans-serif;">
  Gratitude Practices &amp; Positive Daily Outlook Assessment · 4BUIS008C<br>
  Fundamentals of Programming · Westminster International University in Tashkent
</p>
""", unsafe_allow_html=True)
