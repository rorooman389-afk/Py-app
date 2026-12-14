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


ADD_PIN = get_secret_pin("ADD_PIN", "2013")
ADMIN_PIN = get_secret_pin("ADMIN_PIN", "1985")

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
    @import url('https://fonts.googleapis.com/css2?family=Spline+Sans+Mono:wght@400;500&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=block');

    html, body, [class*='css'], [data-testid='stAppViewContainer'] {
        font-family: 'Tajawal', sans-serif !important;
        direction: rtl;
        text-align: right;
        background-color: #F9F9FD !important;
        color: #1A1C1F;
    }
    #MainMenu, footer {visibility: hidden;}
    [data-testid='stHeader'] {background: transparent !important;}

    .ms-icon {
        font-family: 'Material Symbols Outlined';
        font-weight: normal;
        font-style: normal;
        display: inline-block;
        line-height: 1 !important;
        text-transform: none;
        letter-spacing: normal;
        word-wrap: normal;
        white-space: nowrap;
        direction: ltr;
        vertical-align: middle;
    }

    /* الترويسة المؤسسية وفق التصميم الجديد */
    .moe-dash-header {
        background: #0D3B66;
        color: #FFFFFF;
        padding: 16px 24px;
        border-radius: 12px;
        border-bottom: 4px solid #D4AF37;
        margin-bottom: 16px;
        box-shadow: 0 1px 3px rgba(0, 37, 70, 0.12);
    }
    .moe-dash-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 16px;
    }
    .moe-dash-brand {
        display: flex;
        align-items: center;
        gap: 16px;
    }
    .moe-dash-emblem {
        width: 48px;
        height: 48px;
        border-radius: 9999px;
        background: #002546;
        border: 1px solid #D4AF37;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #D4AF37;
        font-size: 22px;
        flex-shrink: 0;
    }
    .moe-dash-sub {
        font-size: 12px;
        font-weight: 500;
        line-height: 16px;
        color: #81A6D7;
        display: block;
    }
    .moe-dash-title {
        font-size: 22px;
        font-weight: 700;
        line-height: 30px;
        margin: 0;
        color: #FFFFFF;
    }
    .moe-dash-date {
        background: #002546;
        border: 1px solid rgba(195, 198, 208, 0.4);
        border-radius: 8px;
        padding: 8px 16px;
        font-family: 'Spline Sans Mono', monospace;
        font-size: 13px;
        font-weight: 500;
        line-height: 18px;
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-variant-numeric: tabular-nums;
    }

    /* عنوان القسم التمهيدي */
    .moe-hero-bar {
        margin: 8px 0 16px 0;
        display: flex;
        flex-direction: column;
        gap: 4px;
    }
    .moe-hero-h2 {
        font-size: 26px;
        font-weight: 700;
        line-height: 34px;
        color: #1A1C1F;
        margin: 0;
    }
    .moe-hero-p {
        font-size: 15px;
        font-weight: 400;
        line-height: 24px;
        color: #42474F;
        margin: 0;
    }

    /* بطاقات المؤشرات KPI */
    .moe-kpi-card {
        height: 100%;
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        border-radius: 12px;
        padding: 20px 24px;
        box-shadow: 0 1px 3px rgba(26, 28, 31, 0.05);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 8px;
        margin-bottom: 12px;
    }
    .moe-kpi-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        font-size: 13px;
        font-weight: 500;
        line-height: 18px;
        color: #42474F;
    }
    .moe-kpi-val {
        font-size: 36px;
        font-weight: 800;
        line-height: 44px;
        font-variant-numeric: tabular-nums;
        color: #1A1C1F;
    }
    .moe-kpi-val.pos { color: #006C4E; }
    .moe-kpi-val.err { color: #BA1A1A; }

    /* حاويات ولوحات التصميم */
    .moe-type-strip-box {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        border-radius: 16px;
        padding: 20px 24px;
        margin-bottom: 16px;
        box-shadow: 0 1px 3px rgba(26, 28, 31, 0.05);
    }
    .moe-type-strip-label {
        font-size: 18px;
        font-weight: 700;
        line-height: 26px;
        color: #002546;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .moe-panel {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 1px 3px rgba(26, 28, 31, 0.05);
    }
    .moe-panel-title {
        font-size: 18px;
        font-weight: 700;
        line-height: 26px;
        color: #1A1C1F;
        border-bottom: 1px solid #C3C6D0;
        padding-bottom: 10px;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .moe-bar-row { margin-bottom: 14px; }
    .moe-bar-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 14px;
        line-height: 22px;
        color: #1A1C1F;
        margin-bottom: 6px;
    }
    .moe-bar-num {
        font-family: 'Spline Sans Mono', monospace;
        font-size: 13px;
        font-weight: 500;
        font-variant-numeric: tabular-nums;
        color: #1A1C1F;
    }
    .moe-bar-track {
        width: 100%;
        height: 10px;
        border-radius: 9999px;
        background: #EEEDF2;
        overflow: hidden;
    }
    .moe-bar-fill {
        height: 100%;
        border-radius: 9999px;
        transition: width 350ms cubic-bezier(0.2, 0, 0, 1);
    }

    /* بطاقات السجلات */
    .glass-record-card {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        padding: 16px 20px;
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 1px 3px rgba(26, 28, 31, 0.05);
    }
    .border-positive { border-right: 5px solid #006C4E; }
    .border-negative { border-right: 5px solid #BA1A1A; }
    .border-neutral { border-right: 5px solid #125DB2; }
    .pill-positive {
        background: #87F8C9;
        color: #002115;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 13px;
        font-weight: 700;
        line-height: 18px;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }
    .pill-negative {
        background: #FFDAD6;
        color: #930009;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 13px;
        font-weight: 700;
        line-height: 18px;
        display: inline-flex;
        align-items: center;
        gap: 4px;
    }

    /* أزرار التحكم والنماذج */
    div[data-testid='stFormSubmitButton'] > button,
    button[kind='primary'] {
        background-color: #002546 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        min-height: 48px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        transition: background-color 120ms ease-out !important;
    }
    div[data-testid='stFormSubmitButton'] > button:hover,
    button[kind='primary']:hover {
        background-color: #0D3B66 !important;
    }
    button[kind='secondary'] {
        background-color: #FFFFFF !important;
        color: #002546 !important;
        border: 1px solid #C3C6D0 !important;
        border-radius: 8px !important;
        min-height: 48px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        transition: background-color 120ms ease-out !important;
    }
    button[kind='secondary']:hover {
        background-color: #F3F3F7 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# الترويسة المؤسسية
st.markdown(
    f"""
    <header class='moe-dash-header'>
        <div class='moe-dash-top'>
            <div class='moe-dash-brand'>
                <div class='moe-dash-emblem'>
                    <span class='ms-icon' aria-hidden='true'>school</span>
                </div>
                <div>
                    <span class='moe-dash-sub'>سلطنة عمان — وزارة التعليم</span>
                    <h1 class='moe-dash-title'>نظام تسجيل المخالفات والتعزيزات المدرسية</h1>
                </div>
            </div>
            <div class='moe-dash-date'>
                <span class='ms-icon' style='color: #D4AF37; font-size: 16px;' aria-hidden='true'>calendar_today</span>
                <span>{current_date} | {current_time}</span>
            </div>
        </div>
    </header>
    """,
    unsafe_allow_html=True,
)

# أزرار التنقل بين النوافذ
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
    <section class='moe-hero-bar'>
        <h2 class='moe-hero-h2'>{hero_heading}</h2>
        <p class='moe-hero-p'>{hero_subtext}</p>
    </section>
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
    icon_name = "star" if is_pos else "warning"

    card_html = f"""
        <div class='glass-record-card {b_cls}'>
            <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; gap: 8px; flex-wrap: wrap;'>
                <span class='{p_cls}'>
                    <span class='ms-icon' style='font-size: 16px;' aria-hidden='true'>{icon_name}</span>
                    <span>{rec["type"]}</span>
                </span>
                <span style='color: #42474F; font-size: 13px; font-family: "Spline Sans Mono", monospace; font-variant-numeric: tabular-nums;'>
                    {rec["date"]} | {rec["time"]}
                </span>
            </div>
            <div style='font-size: 16px; font-weight: 700; color: #1A1C1F; margin-bottom: 4px;'>
                معرف / اسم الطالب: {rec["id"]} &nbsp;•&nbsp; الفصل: {rec["class"]}
            </div>
            <div style='color: #42474F; font-size: 15px; line-height: 24px;'>{rec["details"]}</div>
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
with k1:
  st.markdown(
      f"""
        <article class='moe-kpi-card'>
            <div class='moe-kpi-head'>
                <span>إجمالي السجلات</span>
                <span class='ms-icon' style='color: #002546; font-size: 18px;' aria-hidden='true'>analytics</span>
            </div>
            <div class='moe-kpi-val'>{total_records}</div>
        </article>
        """,
      unsafe_allow_html=True,
  )
with k2:
  st.markdown(
      f"""
        <article class='moe-kpi-card'>
            <div class='moe-kpi-head'>
                <span>التعزيزات</span>
                <span class='ms-icon' style='color: #006C4E; font-size: 18px;' aria-hidden='true'>star</span>
            </div>
            <div class='moe-kpi-val pos'>{reinforcements_count}</div>
        </article>
        """,
      unsafe_allow_html=True,
  )
with k3:
  st.markdown(
      f"""
        <article class='moe-kpi-card'>
            <div class='moe-kpi-head'>
                <span>المخالفات</span>
                <span class='ms-icon' style='color: #9B4500; font-size: 18px;' aria-hidden='true'>warning</span>
            </div>
            <div class='moe-kpi-val'>{violations_count}</div>
        </article>
        """,
      unsafe_allow_html=True,
  )
with k4:
  st.markdown(
      f"""
        <article class='moe-kpi-card'>
            <div class='moe-kpi-head'>
                <span>مخالفات جسيمة</span>
                <span class='ms-icon' style='color: #BA1A1A; font-size: 18px;' aria-hidden='true'>report</span>
            </div>
            <div class='moe-kpi-val err'>{high_severity_count}</div>
        </article>
        """,
      unsafe_allow_html=True,
  )


def render_record_type_strip():
  options = ["تعزيز إيجابي", "مخالفة سلوكية"]
  if hasattr(st, "segmented_control"):
    picked = st.segmented_control(
        "اختر نوع السجل من الشريط:",
        options=options,
        default="تعزيز إيجابي",
        selection_mode="single",
        key="record_type_strip",
    )
    chosen = picked or "تعزيز إيجابي"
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
      """
        <div class='moe-type-strip-box'>
            <div class='moe-type-strip-label'>
                <span class='ms-icon' aria-hidden='true'>category</span>
                <span>تحديد نوع السجل المدرسي</span>
            </div>
        """,
      unsafe_allow_html=True,
  )
  record_type = render_record_type_strip()
  st.markdown("</div>", unsafe_allow_html=True)

  with st.form("data_form", clear_on_submit=True):
    st.markdown(
        """
            <div class='moe-panel-title'>
                <span class='ms-icon' style='color: #002546;' aria-hidden='true'>person</span>
                <span>بيانات الطالب</span>
            </div>
            """,
        unsafe_allow_html=True,
    )

    col_f1, col_f2 = st.columns(2)
    with col_f1:
      student_id = st.text_input(
          "معرف / اسم الطالب *", placeholder="مثال: سالم بن حمد البلوشي"
      )
    with col_f2:
      student_class = st.text_input("الفصل الدراسي *", placeholder="مثال: 10/2")

    st.markdown(
        """
            <div class='moe-panel-title' style='margin-top: 18px;'>
                <span class='ms-icon' style='color: #002546;' aria-hidden='true'>edit_note</span>
                <span>وصف الواقعة ورمز التحقق</span>
            </div>
            """,
        unsafe_allow_html=True,
    )
    details = st.text_area(
        "تفاصيل الواقعة والملاحظات *",
        height=110,
        placeholder=(
            "اكتب وصفاً موضوعياً ودقيقاً لما حدث، مع ذكر مكان الواقعة..."
        ),
    )

    col_p1, col_p2 = st.columns(2)
    with col_p1:
      if record_type == "مخالفة":
        level_label = st.selectbox(
            "درجة الخطورة / المتابعة",
            [
                "بسيطة — تنبيه وتوجيه مباشر",
                "متوسطة — إشعار ولي الأمر",
                "جسيمة — إحالة للإدارة",
            ],
        )
      else:
        level_label = st.selectbox(
            "مجال التعزيز",
            [
                "تفوق ومشاركة صفية",
                "انضباط والتزام سلوكي",
                "مبادرة وتعاون طلابي",
            ],
        )
    with col_p2:
      add_pin = st.text_input("رمز الحماية للإضافة *", type="password")

    submitted = st.form_submit_button(
        "💾 حفظ وتسجيل البيان", use_container_width=True
    )

    if submitted:
      if add_pin != ADD_PIN:
        st.error("❌ رمز الحماية للإضافة غير صحيح.")
      elif student_id.strip() and student_class.strip() and details.strip():
        clean_id = student_id.replace("|", "/").strip()
        clean_class = student_class.replace("|", "/").strip()
        clean_details = (
            f"{details.replace(chr(10), ' ').replace('|', '-').strip()} [{level_label}]"
        )

        new_entry = (
            f"النوع: {record_type} | المعرف: {clean_id} | التفاصيل:"
            f" {clean_details} | التاريخ: {current_date} | الساعة:"
            f" {current_time} | الفصل: {clean_class}\n"
        )

        with open(FILE_PATH, "a", encoding="utf-8") as f:
          f.write(new_entry)

        if record_type == "تعزيز":
          st.session_state.show_balloons = True
        else:
          st.session_state.show_rain = True

        st.session_state.flash_msg = (
            "✅ تم حفظ وتسجيل البيان في سجل الطالب بنجاح."
        )
        st.rerun()
      else:
        st.warning("⚠️ يرجى تعبئة جميع الحقول الإلزامية قبل الحفظ.")
else:
  left_col, right_col = st.columns([7, 5])

  with left_col:
    pos_pct = (
        round((reinforcements_count / total_records) * 100)
        if total_records
        else 0
    )
    neg_pct = (
        round((violations_count / total_records) * 100) if total_records else 0
    )
    st.markdown(
        f"""
        <div class='moe-panel'>
            <div class='moe-panel-title'>📊 توزيع السجلات حسب النوع</div>
            <div class='moe-bar-row'>
                <div class='moe-bar-meta'>
                    <span>التعزيزات الإيجابية</span>
                    <span class='moe-bar-num'>{reinforcements_count} ({pos_pct}%)</span>
                </div>
                <div class='moe-bar-track'>
                    <div class='moe-bar-fill' style='width: {pos_pct}%; background: #006C4E;'></div>
                </div>
            </div>
            <div class='moe-bar-row' style='margin-bottom: 0;'>
                <div class='moe-bar-meta'>
                    <span>المخالفات السلوكية</span>
                    <span class='moe-bar-num'>{violations_count} ({neg_pct}%)</span>
                </div>
                <div class='moe-bar-track'>
                    <div class='moe-bar-fill' style='width: {neg_pct}%; background: #BA1A1A;'></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

  with right_col:
    low_pct = (
        round((low_severity_count / violations_count) * 100)
        if violations_count
        else 0
    )
    med_pct = (
        round((medium_severity_count / violations_count) * 100)
        if violations_count
        else 0
    )
    high_pct = (
        round((high_severity_count / violations_count) * 100)
        if violations_count
        else 0
    )

    st.markdown(
        f"""
        <div class='moe-panel'>
            <div class='moe-panel-title'>🎯 توزيع المخالفات حسب درجة الخطورة</div>
            <div class='moe-bar-row'>
                <div class='moe-bar-meta'>
                    <span>بسيطة</span>
                    <span class='moe-bar-num'>{low_severity_count} ({low_pct}%)</span>
                </div>
                <div class='moe-bar-track'>
                    <div class='moe-bar-fill' style='width: {low_pct}%; background: #002546;'></div>
                </div>
            </div>
            <div class='moe-bar-row'>
                <div class='moe-bar-meta'>
                    <span>متوسطة</span>
                    <span class='moe-bar-num'>{medium_severity_count} ({med_pct}%)</span>
                </div>
                <div class='moe-bar-track'>
                    <div class='moe-bar-fill' style='width: {med_pct}%; background: #9B4500;'></div>
                </div>
            </div>
            <div class='moe-bar-row' style='margin-bottom: 0;'>
                <div class='moe-bar-meta'>
                    <span>جسيمة</span>
                    <span class='moe-bar-num'>{high_severity_count} ({high_pct}%)</span>
                </div>
                <div class='moe-bar-track'>
                    <div class='moe-bar-fill' style='width: {high_pct}%; background: #BA1A1A;'></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")
st.markdown("### 📋 السجلات المسجلة")

if parsed_records:
  f_col1, f_col2, f_col3 = st.columns([2, 2, 1])
  with f_col1:
    search_query = st.text_input(
        "🔍 بحث باسم الطالب أو التفاصيل:",
        placeholder="اكتب للبحث...",
    ).strip()
  with f_col2:
    all_classes = sorted(
        list(set(r["class"] for r in parsed_records if r.get("valid")))
    )
    selected_class = st.selectbox("🏫 تصفية حسب الفصل:", ["الكل"] + all_classes)
  with f_col3:
    filter_type = st.selectbox("📌 النوع:", ["الكل", "تعزيز", "مخالفة"])

  filtered_records = []
  for rec in reversed(parsed_records):
    if filter_type != "الكل" and rec.get("type") != filter_type:
      continue
    if selected_class != "الكل" and rec.get("class") != selected_class:
      continue
    if search_query and search_query not in rec.get("raw", ""):
      continue
    filtered_records.append(rec)

  st.caption(f"عرض {len(filtered_records)} من أصل {total_records} سجل")

  for rec in filtered_records:
    render_card(rec)

  st.markdown("")
  dl_col1, dl_col2 = st.columns(2)
  with dl_col1:
    st.download_button(
        label="📥 تحميل السجلات نصياً (TXT)",
        data="\n".join(lines) + "\n",
        file_name=f"school_records_{current_date}.txt",
        mime="text/plain",
        use_container_width=True,
    )
  with dl_col2:
    csv_lines = ["النوع,المعرف,الفصل,التفاصيل,التاريخ,الساعة"]
    for r in parsed_records:
      if r.get("valid"):
        row = [
            f'"{r[k]}"'
            for k in ["type", "id", "class", "details", "date", "time"]
        ]
        csv_lines.append(",".join(row))
    csv_data = ("\n".join(csv_lines)).encode("utf-8-sig")

    st.download_button(
        label="📊 تصدير جدول البيانات (Excel / CSV)",
        data=csv_data,
        file_name=f"school_records_{current_date}.csv",
        mime="text/csv",
        use_container_width=True,
    )

  st.markdown("")
  with st.expander("🔒 إدارة وحذف السجلات"):
    entered_pin = st.text_input(
        "أدخل رمز الحماية (PIN):", type="password", key="admin_pin_input"
    )

    if entered_pin == ADMIN_PIN:
      st.success("✅ تم فتح لوحة التحكم بنجاح!")
      indexed_lines = list(enumerate(lines))
      selected_idx = st.selectbox(
          "اختر السجل المراد حذفه:",
          options=[i for i, _ in indexed_lines],
          format_func=lambda i: (
              f"#{i + 1}: {lines[i][:65]}..."
              if len(lines[i]) > 65
              else f"#{i + 1}: {lines[i]}"
          ),
      )

      if st.button("حذف السجل المحدد", type="primary", use_container_width=True):
        updated_lines = [l for i, l in indexed_lines if i != selected_idx]
        with open(FILE_PATH, "w", encoding="utf-8") as f:
          f.write("\n".join(updated_lines) + ("\n" if updated_lines else ""))
        st.session_state.flash_msg = "تم حذف السجل المحدد بنجاح!"
        st.rerun()

      st.markdown("---")
      confirm_delete_all = st.checkbox(
          "أؤكد رغبتي في حذف ملف السجلات بالكامل نهائياً",
          key="confirm_delete_all_cb",
      )
      if st.button(
          "حذف ملف السجلات بالكامل",
          type="secondary",
          use_container_width=True,
          disabled=not confirm_delete_all,
      ):
        if os.path.exists(FILE_PATH):
          os.remove(FILE_PATH)
        st.session_state.flash_msg = "تم حذف ملف السجلات بالكامل!"
        st.rerun()
    elif entered_pin:
      st.error("❌ الرمز المدخل غير صحيح. يرجى المحاولة مجدداً.")
else:
  st.info("لا توجد سجلات مسجلة حتى الآن.")
