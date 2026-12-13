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
        color
