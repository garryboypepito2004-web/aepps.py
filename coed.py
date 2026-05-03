import smtplib
import pandas as pd
import streamlit as st
from email.message import EmailMessage
from datetime import datetime

# ═════════════════ CONFIGURATION ═════════════════
SENDER_EMAIL = "garryboypepito71@gmail.com"
SENDER_PASSWORD = "fhyv cimp gync wjmj"

RECEIVER_EMAILS = [
    "garryboypepito2004@gmail.com",
    "garryboypepito08@gmail.com",
    "pepitoanita52@gmail.com",
    "ailyn_peps0678@yahoo.com"
]
# ═════════════════════════════════════════════════

# --- EMERALD UI STYLING ---
st.set_page_config(page_title="AILYN PAYROLL PRO", layout="centered")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap');
    .stApp { 
        background: linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.8)), 
                    url('https://images.unsplash.com/photo-1504307651254-35680f356dfd?q=80&w=2070&auto=format&fit=crop'); 
        background-size: cover; background-attachment: fixed; 
    }
    [data-testid="stVerticalBlock"] > div > [data-testid="stVerticalBlock"] { 
        background: rgba(16, 45, 30, 0.4) !important; 
        backdrop-filter: blur(15px); border-radius: 30px; padding: 40px;
        border: 1px solid rgba(52, 211, 153, 0.3) !important; 
    }
    .stButton>button { 
        background: rgba(52, 211, 153, 0.1) !important; color: #34d399 !important; 
        border: 1px solid rgba(52, 211, 153, 0.4) !important;
        height: 50px !important; border-radius: 12px !important;
        font-weight: 900 !important; width: 100%;
    }
    .worker-card {
        background: rgba(255, 255, 255, 0.05); padding: 15px; 
        border-radius: 10px; border-left: 4px solid #34d399; margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATES ---
if 'payroll_list' not in st.session_state: st.session_state.payroll_list = []

def generate_html_receipt(records):
    date_str = datetime.now().strftime("%B %d, %Y | %I:%M %p")
    total_net = sum(r['Net Pay'] for r in records)
    
    rows = "".join([f"""
        <tr>
            <td style="padding:12px; border-bottom:1px solid #eee;"><b>{r['Worker']}</b></td>
            <td style="padding:12px; border-bottom:1px solid #eee; text-align:center;">{r['Days']}</td>
            <td style="padding:12px; border-bottom:1px solid #eee; text-align:right;">{r['Rate']:,.2f}</td>
            <td style="padding:12px; border-bottom:1px solid #eee; text-align:right; color:#d32f2f;">({r['CA']:,.2f})</td>
            <td style="padding:12px; border-bottom:1px solid #eee; text-align:right; font-weight:bold; color:#1b5e20;">{r['Net Pay']:,.2f}</td>
        </tr>
    """ for r in records])

    html = f"""
    <div style="max-width: 800px; margin: auto; background: white; border-top: 10px solid #1b5e20; padding: 40px; border-radius: 8px; font-family: sans-serif;">
        <h1 style="color: #1b5e20; margin: 0;">AILYN CONSTRUCTION</h1>
        <p style="color: #666;">Official Labor Payroll | {date_str}</p>
        <table style="width: 100%; border-collapse: collapse; margin-top: 20px;">
            <tr style="background: #1b5e20; color: white; font-size: 12px; text-transform: uppercase;">
                <th style="padding:10px; text-align:left;">Worker</th>
                <th style="padding:10px; text-align:center;">Days</th>
                <th style="padding:10px; text-align:right;">Rate</th>
                <th style="padding:10px; text-align:right;">C.A.</th>
                <th style="padding:10px; text-align:right;">Net Pay</th>
            </tr>
            {rows}
        </table>
        <div style="background: #1b5e20; color: white; padding: 25px; margin-top: 20px; text-align: right; border-radius: 5px;">
            <span style="font-size: 14px;">TOTAL PAYROLL AMOUNT</span><br>
            <span style="font-size: 32px; font-weight: bold;">PHP {total_net:,.2f}</span>
        </div>
        <p style="text-align: center; margin-top: 30px; font-weight: bold; color: #1b5e20;">
            THANK YOU FOR YOUR TIME TO SEE THIS EMAIL TAYLIN ❤️
        </p>
    </div>
    """
    return html, total_net

# --- APP HEADER ---
st.markdown("<h1 style='text-align:center; color:white;'>👷 AILYN <span style='color:#34d399;'>PAYROLL</span></h1>", unsafe_allow_html=True)

# --- ENTRY FORM ---
with st.form("worker_form", clear_on_submit=True):
    name = st.text_input("WORKER NAME").upper()
    c1, c2, c3 = st.columns(3)
    days = c1.number_input("DAYS", min_value=0.0, step=0.5)
    rate = c2.selectbox("RATE", [800, 650, 500])
    ca = c3.number_input("CASH ADVANCE", min_value=0.0)
    
    if st.form_submit_button("ADD TO PAYROLL"):
        if name:
            net_pay = (days * rate) - ca
            st.session_state.payroll_list.append({
                "Worker": name, "Days": days, "Rate": rate, "CA": ca, "Net Pay": net_pay
            })
            st.rerun()

# --- DISPLAY & ACTIONS ---
if st.session_state.payroll_list:
    st.write("### Worker Summary")
    for idx, item in enumerate(st.session_state.payroll_list):
        st.markdown(f"""<div class="worker-card">
            <span style="color:#34d399; font-weight:bold;">{item['Worker']}</span> | 
            Net: <b>PHP {item['Net Pay']:,.2f}</b><br>
            <small style="color:#aaa;">{item['Days']} Days @ {item['Rate']} (CA: -{item['CA']})</small>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    
    if st.button("🚀 SEND REPORT TO TAYLIN"):
        html_report, total_val = generate_html_receipt(st.session_state.payroll_list)
        try:
            msg = EmailMessage()
            msg['Subject'] = f"Worker Payroll Report | PHP {total_val:,.2f}"
            msg['From'] = f"Ailyn Payroll <{SENDER_EMAIL}>"
            msg['To'] = ", ".join(RECEIVER_EMAILS)
            
            email_body = f"""
            <html><body>
                <p>Hi <b>Taylin</b>,</p>
                <p>Attached is the payroll for our construction workers:</p>
                {html_report}
            </body></html>
            """
            msg.add_alternative(email_body, subtype='html')

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
                server.send_message(msg)
            st.success("✅ EMAIL SENT SUCCESSFULLY!")
            
            # Allow manual download if needed
            st.download_button("📥 DOWNLOAD COPY", data=html_report, file_name="Payroll_Report.html")
        except Exception as e:
            st.error(f"Error: {e}")

    if st.button("🔄 RESET ALL"):
        st.session_state.payroll_list = []
        st.rerun()
else:
    st.info("No workers added to the list yet.")