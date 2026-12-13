from datetime import datetime, timedelta, timezone
import os
import streamlit as st

st.set_page_config(
    page_title="نظام السجل المدرسي",
    page_icon="🇴🇲",
    layout="wide",
)

defaults = {
    "show_balloons": False,
    "show_rain": False,
    "flash_msg": None,
    "active_window": "النافذة الرئيسية",
}
for k, v in defaults.items():
  if k not in st.session_state:
    st.session_state[k] = v


def get_secret_pin(key_name, default_pin):
  try:
    if key_name in st.secrets:
      return str(st.secrets[key_name])
  except Exception:
    pass
  return os.getenv(key_name, default_pin)


ADD_PIN = get_secret_pin("ADD_PIN", "1234")
ADMIN_PIN = get_secret_pin("ADMIN_PIN", "2013")

if st.session_state.show_balloons:
  st.balloons()
  st.session_state.show_balloons = False

if st.session_state.show_rain:
  st.markdown(
      """
        <style>
        @keyframes rain-fall {
            0% { transform: translateY(-10vh); opacity: 1; }
            100% { transform: translateY(110vh); opacity: 0.2; }
        }
        .rain-drop {
            position: fixed;
            top: -10vh;
            font-size: 24px;
            z-index: 9999;
            pointer-events: none;
            animation: rain-fall 2.8s linear forwards;
        }
        </style>
        """
      + "".join([
          f"<div class='rain-drop' style='left: {8 + i*8}%; animation-delay:"
          f" {(i%5)*0.2}s;'>{'🌧️' if i%3==1 else '💧'}</div>"
          for i in range(11)
      ]),
      unsafe_allow_html=True,
  )
  st.session_state.show_rain = False

oman_tz = timezone(timedelta(hours=4))
now = datetime.now(oman_tz)
current_date = now.strftime("%Y-%m-%d")
current_time = now.strftime("%H:%M:%S")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');
    html, body, [class*='css'], [data-testid='stAppViewContainer'] {
        font-family: 'Tajawal', sans-serif !important;
        direction: rtl;
        text-align: right;
        background-color: #F9F9FD !important;
        color: #1A1C1F;
    }
    #MainMenu, footer {visibility: hidden;}
    [data-testid='stHeader'] {background: transparent !important;}

    .moe-dash-header {
        background: #0D3B66;
        color: #FFFFFF;
        padding: 18px 24px;
        border-radius: 12px;
        border-bottom: 4px solid #D4AF37;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(0, 37, 70, 0.12);
    }
    .moe-dash-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
    }
    .moe-dash-brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .moe-dash-emblem {
        width: 48px;
        height: 48px;
        border-radius: 999px;
        background: #002546;
        border: 1px solid #D4AF37;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        flex-shrink: 0;
    }
    .moe-dash-sub { font-size: 12px; font-weight: 500; color: #81A6D7; display: block; }
    .moe-dash-title { font-size: 22px; font-weight: 700; margin: 2px 0 0 0; color: #FFFFFF; }
    .moe-dash-date {
        background: #002546;
        border: 1px solid rgba(129, 166, 215, 0.35);
        border-radius: 8px;
        padding: 8px 14px;
        font-size: 13px;
        font-weight: 700;
        color: #FFFFFF;
    }
    .moe-hero-bar { margin: 16px 0 20px 0; }
    .moe-hero-h2 { font-size: 26px; font-weight: 700; color: #1A1C1F; margin: 0 0 4px 0; }
    .moe-hero-p { font-size: 15px; color: #42474F; margin: 0; }

    .moe-type-strip-box {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        border-radius: 14px;
        padding: 14px 18px;
        margin-bottom: 16px;
        box-shadow: 0 2px 8px rgba(26, 28, 31, 0.04);
    }
    .moe-type-strip-label {
        font-size: 15px;
        font-weight: 700;
        color: #002546;
        margin-bottom: 8px;
    }

    .moe-panel {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        border-radius: 16px;
        padding: 22px 24px;
        margin-bottom: 20px;
        box-shadow: 0 2px 8px rgba(26, 28, 31, 0.04);
    }
    .moe-panel-title {
        font-size: 18px;
        font-weight: 700;
        color: #1A1C1F;
        border-bottom: 1px solid #C3C6D0;
        padding-bottom: 12px;
        margin-bottom: 16px;
    }
    .moe-bar-row { margin-bottom: 14px; }
    .moe-bar-meta { display: flex; justify-content: space-between; font-size: 14px; color: #1A1C1F; margin-bottom: 6px; }
    .moe-bar-track { width: 100%; height: 12px; border-radius: 999px; background: #EEEDF2; overflow: hidden; }
    .moe-bar-fill { height: 100%; border-radius: 999px; transition: width 0.4s ease; }

    .glass-record-card {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        padding: 16px 20px;
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(26, 28, 31, 0.04);
    }
    .border-positive { border-right: 5px solid #006C4E; }
    .border-negative { border-right: 5px solid #BA1A1A; }
    .border-neutral { border-right: 5px solid #125DB2; }
    .pill-positive { background: #87F8C9; color: #002115; padding: 4px 12px; border-radius: 999px; font-size: 13px; font-weight: 700; }
    .pill-negative { background: #FFDAD5; color: #930009; padding: 4px 12px; border-radius: 999px; font-size: 13px; font-weight: 700; }

    div[data-testid='stFormSubmitButton'] > button,
    button[kind='primary'] {
        background-color: #002546 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    div[data-testid='stFormSubmitButton'] > button:hover,
    button[kind='primary']:hover {
        background-color: #0D3B66 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class='moe-dash-header'>
        <div class='moe-dash-top'>
            <div class='moe-dash-brand'>
                <div class='moe-dash-emblem'>🇴🇲</div>
                <div>
                    <span class='moe-dash-sub'>سلطنة عمان — وزارة التعليم</span>
                    <h1 class='moe-dash-title'>نظام تسجيل المخالفات والتعزيزات المدرسية</h1>
                </div>
            </div>
            <div class='moe-dash-date'>📅 {current_date} | ⏰ {current_time}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

nav_col1, nav_col2 = st.columns(2)
with nav_col1:
  if st.button(
      "📊 النافذة الرئيسية (التحليلات والسجلات)",
      key="nav_main_btn",
      type=(
          "primary"
          if st.session_state.active_window == "النافذة الرئيسية"
          else "secondary"
      ),
      use_container_width=True,
  ):
    st.session_state.active_window = "النافذة الرئيسية"
    st.rerun()

with nav_col2:
  if st.button(
      "➕ إضافة تعزيز أو مخالفة",
      key="nav_add_btn",
      type=(
          "primary"
          if st.session_state.active_window == "إضافة تعزيز أو مخالفة"
          else "secondary"
      ),
      use_container_width=True,
  ):
    st.session_state.active_window = "إضافة تعزيز أو مخالفة"
    st.rerun()

is_add_window = st.session_state.active_window == "إضافة تعزيز أو مخالفة"
hero_heading = (
    "إضافة تعزيز أو مخالفة مدرسية جديدة"
    if is_add_window
    else "لوحة تحليلات وتقارير السجل المدرسي"
)
hero_subtext = (
    "نافذة مخصصة لتوثيق التعزيزات الإيجابية والمخالفات السلوكية بدقة وفق"
    " الهوية المعتمدة."
    if is_add_window
    else "مؤشرات الأداء السلوكي وتوزيع السجلات والبطاقات المسجلة للفصل"
    " الدراسي."
)

st.markdown(
    f"""
    <div class='moe-hero-bar'>
        <h2 class='moe-hero-h2'>{hero_heading}</h2>
        <p class='moe-hero-p'>{hero_subtext}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.session_state.flash_msg:
  st.success(st.session_state.flash_msg)
  st.session_state.flash_msg = None


def parse_record(line_text):
  parts = [p.strip() for p in line_text.split("|")]
  if len(parts) >= 6:
    return {
        "type": parts[0].replace("النوع:", "").strip(),
        "id": parts[1].replace("المعرف:", "").strip(),
        "details": parts[2].replace("التفاصيل:", "").strip(),
        "date": parts[3].replace("التاريخ:", "").strip(),
        "time": parts[4].replace("الساعة:", "").strip(),
        "class": parts[5].replace("الفصل:", "").strip(),
        "raw": line_text,
        "valid": True,
    }
  return {"raw": line_text, "valid": False}


def render_card(rec):
  if rec["valid"]:
    is_pos = rec["type"] == "تعزيز"
    b_cls = "border-positive" if is_pos else "border-negative"
    p_cls = "pill-positive" if is_pos else "pill-negative"
    icon = "🌟" if is_pos else "⚠️"

    card_html = f"""
        <div class='glass-record-card {b_cls}'>
            <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;'>
                <span class='{p_cls}'>{icon} {rec["type"]}</span>
                <span style='color: #42474F; font-size: 13px;'>📅 {rec["date"]} | ⏰ {rec["time"]}</span>
            </div>
            <div style='font-size: 16px; font-weight: 700; color: #1A1C1F; margin-bottom: 4px;'>
                معرف / اسم الطالب: {rec["id"]} &nbsp;•&nbsp; الفصل: {rec["class"]}
            </div>
            <div style='color: #42474F; font-size: 15px;'>{rec["details"]}</div>
        </div>
        """
    st.markdown(card_html, unsafe_allow_html=True)
  else:
    st.markdown(
        f"<div class='glass-record-card border-neutral'>{rec['raw']}</div>",
        unsafe_allow_html=True,
    )


FILE_PATH = "R.txt"
data = ""
if os.path.exists(FILE_PATH):
  with open(FILE_PATH, "r", encoding="utf-8") as f:
    data = f.read()

lines = [line.strip() for line in data.splitlines() if line.strip()]
parsed_records = [parse_record(line) for line in lines]

violations = [r for r in parsed_records if r.get("type") == "مخالفة"]
reinforcements = [r for r in parsed_records if r.get("type") == "تعزيز"]

violations_count = len(violations)
reinforcements_count = len(reinforcements)
total_records = len(lines)

high_severity_count = sum(
    1 for r in violations if "[جسيمة" in r.get("details", "")
)
medium_severity_count = sum(
    1 for r in violations if "[متوسطة" in r.get("details", "")
)
low_severity_count = max(
    0, violations_count - high_severity_count - medium_severity_count
)

k1, k2, k3, k4 = st.columns(4)
k1.metric(label="📊 إجمالي السجلات", value=total_records)
k2.metric(label="🌟 التعزيزات", value=reinforcements_count)
k3.metric(label="⚠️ المخالفات", value=violations_count)
k4.metric(label="🚨 مخالفات جسيمة", value=high_severity_count)

st.write("")


def render_record_type_strip():
  options = ["🌟 تعزيز", "⚠️ مخالفة"]
  if hasattr(st, "segmented_control"):
    picked = st.segmented_control(
        "اختر نوع السجل من الشريط:",
        options=options,
        default="🌟 تعزيز",
        selection_mode="single",
        key="record_type_strip",
    )
    chosen = picked or "🌟 تعزيز"
  else:
    chosen = st.radio(
        "اختر نوع السجل من الشريط:",
        options=options,
        horizontal=True,
        key="record_type_strip",
    )
  return "تعزيز" if "تعزيز" in chosen else "مخالفة"


if is_add_window:
  st.markdown(
      "<div class='moe-type-strip-box'><div class='moe-type-strip-label'>📌
