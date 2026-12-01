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
