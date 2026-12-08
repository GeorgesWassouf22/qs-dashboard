import streamlit as st
import yfinance as yf

st.set_page_config(page_title="QS Escape Dashboard", layout="wide")
st.title("🚪 QuantumScape Escape Dashboard")

shares = st.number_input("Nombre d'actions", value=236.0)
pru = st.number_input("PRU ($)", value=6.47)
reinforce = st.slider("Montant du renfort ($)", 0, 3000, 500, 50)

price = float(yf.Ticker("QS").history(period="1d")["Close"].iloc[-1])

invested = shares * pru
value = shares * price
pnl = value - invested
pnl_pct = pnl / invested * 100

new_shares = reinforce / price if price else 0
new_pru = (invested + reinforce) / (shares + new_shares) if (shares + new_shares) else pru
upside = (new_pru / price - 1) * 100

c1,c2,c3,c4 = st.columns(4)
c1.metric("Cours QS", f"{price:.2f} $")
c2.metric("Valeur position", f"{value:.2f} $")
c3.metric("P/L", f"{pnl:.2f} $", f"{pnl_pct:.1f}%")
c4.metric("Nouveau PRU", f"{new_pru:.2f} $")

st.progress(min(max(int(min(upside,100)),0),100))
st.write(f"Hausse nécessaire pour revenir à l'équilibre : **{upside:.1f}%**")

if upside > 100:
    st.error("❌ Tu poursuis ton PRU")
elif upside > 50:
    st.warning("⚠️ Renfort moyen")
else:
    st.success("✅ Renfort efficace")

st.caption("Actualise la page ou active le rafraîchissement automatique du navigateur.")
