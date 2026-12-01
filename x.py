from datetime import datetime, timedelta, timezone
import os
import streamlit as st

st.set_page_config(
    page_title="نظام السجل المدرسي",
    page_icon="🇴🇲",
    layout="centered",
)

if "show_balloons" not in st.session_state:
  st.session_state.show_balloons = False
if "show_rain" not in st.session_state:
  st.session_state.show_rain = False
if "flash_msg" not in st.session_state:
  st.session_state.flash_msg = None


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
      <div class='rain-drop' style='left: 8%; animation-delay: 0.0s;'>💧</div>
      <div class='rain-drop' style='left: 18%; animation-delay: 0.3s;'>🌧️</div>
      <div class='rain-drop' style='left: 28%; animation-delay: 0.1s;'>💧</div>
      <div class='rain-drop' style='left: 38%; animation-delay: 0.5s;'>💧</div>
      <div class='rain-drop' style='left: 48%; animation-delay: 0.2s;'>🌧️</div>
      <div class='rain-drop' style='left: 58%; animation-delay: 0.4s;'>💧</div>
      <div class='rain-drop' style='left: 68%; animation-delay: 0.1s;'>💧</div>
      <div class='rain-drop' style='left: 78%; animation-delay: 0.6s;'>🌧️</div>
      <div class='rain-drop' style='left: 88%; animation-delay: 0.2s;'>💧</div>
      <div class='rain-drop' style='left: 14%; animation-delay: 0.7s;'>💧</div>
      <div class='rain-drop' style='left: 44%; animation-delay: 0.8s;'>💧</div>
      <div class='rain-drop' style='left: 74%; animation-delay: 0.9s;'>💧</div>
      """,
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

    .moe-header {
        background: linear-gradient(135deg, #002546 0%, #0D3B66 60%, #125DB2 100%);
        color: #FFFFFF;
        padding: 20px 24px;
        border-radius: 16px;
        border-bottom: 4px solid #D4AF37;
        margin-bottom: 24px;
        box-shadow: 0 6px 18px rgba(0, 37, 70, 0.12);
    }
    .moe-header-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
    }
    .moe-brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .moe-emblem {
        width: 52px;
        height: 52px;
        border-radius: 50%;
        background: #002546;
        border: 1.5px solid #D4AF37;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
        flex-shrink: 0;
    }
    .moe-sub {
        font-size: 12px;
        font-weight: 500;
        color: #81A6D7;
        display: block;
    }
    .moe-title {
        font-size: 22px;
        font-weight: 800;
        margin: 2px 0 0 0;
        color: #FFFFFF;
    }
    .moe-desc {
        font-size: 14px;
        color: #E2E2E6;
        margin: 10px 0 0 0;
    }
    .moe-date-chip {
        background: #002546;
        border: 1px solid rgba(129, 166, 215, 0.4);
        border-radius: 8px;
        padding: 8px 14px;
        font-size: 13px;
        font-weight: 700;
        color: #FFFFFF;
    }
    .moe-section-title {
        font-size: 18px;
        font-weight: 700;
        color: #002546;
        border-bottom: 1px solid #C3C6D0;
        padding-bottom: 10px;
        margin-bottom: 16px;
    }
    .glass-record-card {
        background: #FFFFFF;
        border: 1px solid #C3C6D0;
        padding: 16px 20px;
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(26, 28, 31, 0.04);
    }
    .border-positive {border-right: 5px solid #006C4E;}
    .border-negative {border-right: 5px solid #BA1A1A;}
    .border-neutral {border-right: 5px solid #125DB2;}
    .pill-positive {
        background: #87F8C9;
        color: #002115;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 700;
    }
    .pill-negative {
        background: #FFDAD5;
        color: #930009;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 700;
    }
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
    <div class='moe-header'>
        <div class='moe-header-top'>
            <div class='moe-brand'>
                <div class='moe-emblem'>🇴🇲</div>
                <div>
                    <span class='moe-sub'>سلطنة عمان — وزارة التعليم</span>
                    <h1 class='moe-title'>نظام السجل المدرسي (تعزيز ومخالفة)</h1>
                </div>
            </div>
            <div class='moe-date-chip'>📅 {current_date} | ⏰ {current_time}</div>
        </div>
        <p class='moe-desc'>نموذج مخصص للمعلمين والإدارة المدرسية لتوثيق المخالفات والتعزيزات السلوكية بدقة وفق اللائحة المعتمدة.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.session_state.flash_msg:
  st.success(st.session_state.flash_msg)
  st.session_state.flash_msg = None


def render_card(line_text):
  try:
    parts = [p.strip() for p in line_text.split("|")]
    if len(parts) >= 6:
      r_type = parts[0].replace("النوع:", "").strip()
      r_id = parts[1].replace("المعرف:", "").strip()
      r_details = parts[2].replace("التفاصيل:", "").strip()
      r_date = parts[3].replace("التاريخ:", "").strip()
      r_time = parts[4].replace("الساعة:", "").strip()
      r_class = parts[5].replace("الفصل:", "").strip()

      is_pos = r_type == "تعزيز"
      b_cls = "border-positive" if is_pos else "border-negative"
      p_cls = "pill-positive" if is_pos else "pill-negative"
      icon = "🌟" if is_pos else "⚠️"

      card_html = f"""
          <div class='glass-record-card {b_cls}'>
              <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;'>
                  <span class='{p_cls}'>{icon} {r_type}</span>
                  <span style='color: #42474F; font-size: 13px;'>📅 {r_date} | ⏰ {r_time}</span>
              </div>
              <div style='font-size: 16px; font-weight: 700; color: #1A1C1F; margin-bottom: 4px;'>
                  معرف / اسم الطالب: {r_id} &nbsp;•&nbsp; الفصل: {r_class}
              </div>
              <div style='color: #42474F; font-size: 15px;'>{r_details}</div>
          </div>
          """
      st.markdown(card_html, unsafe_allow_html=True)
    else:
      st.markdown(
          f"<div class='glass-record-card border-neutral'>{line_text}</div>",
          unsafe_allow_html=True,
      )
  except Exception:
    st.markdown(
        f"<div class='glass-record-card border-neutral'>{line_text}</div>",
        unsafe_allow_html=True,
    )


FILE_PATH = "R.txt"
data = ""
if os.path.exists(FILE_PATH):
  with open(FILE_PATH, "r", encoding="utf-8") as f:
    data = f.read()

lines = [line.strip() for line in data.splitlines() if line.strip()]
violations_count = sum(1 for line in lines if "النوع: مخالفة" in line)
reinforcements_count = sum(1 for line in lines if "النوع: تعزيز" in line)
total_records = len(lines)

col1, col2, col3 = st.columns(3)
col1.metric(label="📊 إجمالي السجلات", value=total_records)
col2.metric(label="🌟 التعزيزات", value=reinforcements_count)
col3.metric(label="⚠️ المخالفات", value=violations_count)

st.write("")

with st.form("data_form", clear_on_submit=True):
  st.markdown(
      "<div class='moe-section-title'>👤 بيانات الطالب وتفاصيل السجل</div>",
      unsafe_allow_html=True,
  )

  col_f1, col_f2, col_f3 = st.columns(3)
  with col_f1:
    record_type = st.selectbox("نوع السجل *", ["تعزيز", "مخالفة"])
  with col_f2:
    student_id = st.text_input(
        "معرف / اسم الطالب *", placeholder="مثال: سالم بن حمد البلوشي"
    )
  with col_f3:
    student_class = st.text_input("الفصل الدراسي *", placeholder="مثال: 10/2")

  st.markdown(
      "<div class='moe-section-title' style='margin-top: 18px;'>📝 وصف الواقعة ورمز التحقق</div>",
      unsafe_allow_html=True,
  )
  details = st.text_area(
      "تفاصيل الواقعة والملاحظات *",
      height=110,
      placeholder=(
          "اكتب وصفاً موضوعياً ودقيقاً لما حدث، مع ذكر مكان الواقعة والإجراء"
          " أو التعزيز..."
      ),
  )

  col_p1, col_p2 = st.columns(2)
  with col_p1:
    severity_level = st.selectbox(
        "درجة المتابعة / الخطورة",
        [
            "بسيطة — تنبيه وتوجيه مباشر",
            "متوسطة — إشعار ولي الأمر",
            "جسيمة — إحالة للإدارة",
        ],
    )
  with col_p2:
    add_pin = st.text_input("رمز الحماية للإضافة *", type="password")

  submitted = st.form_submit_button(
      "💾 حفظ وتسجيل البيان", use_container_width=True
  )

  if submitted:
    if add_pin != ADD_PIN:
      st.error("رمز الحماية للإضافة غير صحيح.")
    elif student_id.strip() and student_class.strip() and details.strip():
      clean_id = student_id.replace("|", "/").strip()
      clean_class = student_class.replace("|", "/").strip()
      clean_details = (
          f"{details.replace(chr(10), ' ').replace('|', '-').strip()} [{severity_level}]"
      )

      new_entry = (
          f"النوع: {record_type} | المعرف: {clean_id} | التفاصيل:"
          f" {clean_details} | التاريخ: {current_date} | الساعة: {current_time}"
          f" | الفصل: {clean_class}\n"
      )

      with open(FILE_PATH, "a", encoding="utf-8") as f:
        f.write(new_entry)

      if record_type == "تعزيز":
        st.session_state.show_balloons = True
      elif record_type == "مخالفة":
        st.session_state.show_rain = True

      st.session_state.flash_msg = (
          "✅ تم حفظ وتسجيل البيان في سجل الطالب بنجاح."
      )
      st.rerun()
    else:
      st.warning("⚠️ يرجى تعبئة جميع الحقول الإلزامية قبل الحفظ.")

st.markdown("---")
st.markdown("### 📋 السجلات المسجلة")

if lines:
  for line in reversed(lines):
    render_card(line)

  st.markdown("")
  st.download_button(
      label="📥 تحميل ملف السجلات (TXT)",
      data="\n".join(lines) + "\n",
      file_name="school_records.txt",
      mime="text/plain",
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
