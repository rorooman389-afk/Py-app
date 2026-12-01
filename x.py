from datetime import datetime, timedelta, timezone
import os
import streamlit as st

st.set_page_config(
    page_title="نظام السجل المدرسي", page_icon="🇴🇲", layout="centered"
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
        <div class="rain-drop" style="left: 8%; animation-delay: 0.0s;">💧</div>
        <div class="rain-drop" style="left: 18%; animation-delay: 0.3s;">🌧️</div>
        <div class="rain-drop" style="left: 28%; animation-delay: 0.1s;">💧</div>
        <div class="rain-drop" style="left: 38%; animation-delay: 0.5s;">💧</div>
        <div class="rain-drop" style="left: 48%; animation-delay: 0.2s;">🌧️</div>
        <div class="rain-drop" style="left: 58%; animation-delay: 0.4s;">💧</div>
        <div class="rain-drop" style="left: 68%; animation-delay: 0.1s;">💧</div>
        <div class="rain-drop" style="left: 78%; animation-delay: 0.6s;">🌧️</div>
        <div class="rain-drop" style="left: 88%; animation-delay: 0.2s;">💧</div>
        <div class="rain-drop" style="left: 14%; animation-delay: 0.7s;">💧</div>
        <div class="rain-drop" style="left: 44%; animation-delay: 0.8s;">💧</div>
        <div class="rain-drop" style="left: 74%; animation-delay: 0.9s;">💧</div>
        """,
      unsafe_allow_html=True,
  )
  st.session_state.show_rain = False

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700&display=swap');
    html, body, [class*='css'], [data-testid='stAppViewContainer'] {
        font-family: 'Tajawal', sans-serif !important;
        direction: rtl;
        text-align: right;
        background-color: #e8f0fe !important;
    }
    #MainMenu, footer {visibility: hidden;}
    [data-testid='stHeader'] {background: transparent !important;}
    .official-header {
        background: linear-gradient(135deg, #0d3b66 0%, #1d63b8 100%);
        padding: 25px;
        border-radius: 18px;
        text-align: center;
        color: white;
        margin-bottom: 22px;
        border-bottom: 4px solid #d4af37;
    }
    .official-header .emblem-badge {
        font-size: 32px;
        background: rgba(255, 255, 255, 0.15);
        width: 68px;
        height: 68px;
        line-height: 68px;
        border-radius: 50%;
        margin: 0 auto 12px auto;
        display: block;
        border: 1.5px solid rgba(212, 175, 55, 0.65);
    }
    .glass-record-card {
        background: rgba(255, 255, 255, 0.85);
        padding: 15px 20px;
        border-radius: 15px;
        margin-bottom: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }
    .border-positive {border-right: 5px solid #10b981;}
    .border-negative {border-right: 5px solid #ef4444;}
    .border-neutral {border-right: 5px solid #1d63b8;}
    .pill-positive {background: #d1fae5; color: #065f46; padding: 3px 12px; border-radius: 20px; font-size: 13px; font-weight: 700;}
    .pill-negative {background: #fee2e2; color: #991b1b; padding: 3px 12px; border-radius: 20px; font-size: 13px; font-weight: 700;}
    </style>
    <div class='official-header'>
        <span class='emblem-badge'>🇴🇲</span>
        <h1>سلطنة عمان - وزارة التعليم</h1>
        <p>نظام سجل المخالفات والتعزيزات المدرسية</p>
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
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;'>
                    <span class='{p_cls}'>{icon} {r_type}</span>
                    <span style='color: #475569; font-size: 13px;'>📅 {r_date} | ⏰ {r_time}</span>
                </div>
                <div style='font-size: 16px; font-weight: 700; color: #0f172a; margin-bottom: 4px;'>
                    معرف الطالب: {r_id} &nbsp;•&nbsp; الفصل: {r_class}
                </div>
                <div style='color: #334155; font-size: 15px;'>{r_details}</div>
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


violations_count = 0
reinforcements_count = 0
data = ""

if os.path.exists("R.txt"):
  with open("R.txt", "r", encoding="utf-8") as f:
    data = f.read()
  for line in data.splitlines():
    if "النوع: مخالفة" in line:
      violations_count += 1
    elif "النوع: تعزيز" in line:
      reinforcements_count += 1

total_records = violations_count + reinforcements_count

col1, col2, col3 = st.columns(3)
col1.metric(label="📊 إجمالي السجلات", value=total_records)
col2.metric(label="🌟 التعزيزات", value=reinforcements_count)
col3.metric(label="⚠️ المخالفات", value=violations_count)

st.write("")

oman_tz = timezone(timedelta(hours=4))
now = datetime.now(oman_tz)
current_date = now.strftime("%Y-%m-%d")
current_time = now.strftime("%H:%M:%S")

st.info(f"📅 التاريخ الحالي: {current_date} | ⏰ الساعة الحالية: {current_time}")

with st.form("data_form", clear_on_submit=True):
  st.markdown("#### 📝 تسجيل بيان جديد (محمي بكلمة مرور)")

  col_f1, col_f2, col_f3 = st.columns(3)
  with col_f1:
    record_type = st.selectbox("نوع السجل", ["تعزيز", "مخالفة"])
  with col_f2:
    student_id = st.text_input("معرف / اسم الطالب")
  with col_f3:
    student_class = st.text_input("الفصل الدراسي (مثال: 10/2)")

  details = st.text_area("التفاصيل والملاحظات")
  add_pin = st.text_input("أدخل رمز الحماية للإضافة:", type="password")

  submitted = st.form_submit_button("💾 حفظ السجل", use_container_width=True)

  if submitted:
    if add_pin != ADD_PIN:
      st.error("رمز الحماية للإضافة غير صحيح")
    elif student_id.strip() and student_class.strip() and details.strip():
      clean_details = details.replace("\n", " ").strip()
      new_entry = (
          f"النوع: {record_type} | المعرف: {student_id.strip()} | التفاصيل:"
          f" {clean_details} | التاريخ: {current_date} | الساعة: {current_time}"
          f" | الفصل: {student_class.strip()}\n"
      )

      with open("R.txt", "a", encoding="utf-8") as f:
        f.write(new_entry)

      if record_type == "تعزيز":
        st.session_state.show_balloons = True
      elif record_type == "مخالفة":
        st.session_state.show_rain = True

      st.session_state.flash_msg = "✅ تم حفظ السجل بنجاح!"
      st.rerun()
    else:
      st.warning("⚠️ يرجى تعبئة جميع الحقول قبل الحفظ.")

st.markdown("---")
st.markdown("#### 📋 السجلات المسجلة")

lines = [line for line in data.splitlines() if line.strip()]

if lines:
  for line in reversed(lines):
    render_card(line)

  st.markdown("")
  st.download_button(
      label="📥 تحميل ملف السجلات (TXT)",
      data=data,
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
      selected_to_delete = st.selectbox(
          "اختر السجل المراد حذفه:",
          options=lines,
          format_func=lambda x: x[:70] + "..." if len(x) > 70 else x,
      )

      if st.button("حذف السجل المحدد", type="primary", use_container_width=True):
        updated_lines = [l for l in lines if l != selected_to_delete]
        with open("R.txt", "w", encoding="utf-8") as f:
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
        if os.path.exists("R.txt"):
          os.remove("R.txt")
        st.session_state.flash_msg = "تم حذف ملف السجلات بالكامل!"
        st.rerun()
    elif entered_pin:
      st.error("❌ الرمز المدخل غير صحيح. يرجى المحاولة مجدداً.")
else:
  st.info("لا توجد سجلات مسجلة حتى الآن.")
