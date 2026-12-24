import streamlit as st

st.set_page_config(page_title="Road Se Bijli", page_icon="⚡")
st.title("⚡ Road Se Bijli - Smart Speed Breaker")
st.write("Bina Solar, Bina Light - Sirf Gaadiyon Se Bijli!")

if "gaadi" not in st.session_state:
    st.session_state.gaadi = 0
    st.session_state.bijli = 0

col1, col2, col3 = st.columns(3)
col1.metric("🚗 Gaadi Guzri", st.session_state.gaadi)
col2.metric("⚡ Bijli Bani", f"{st.session_state.bijli} Watt")
col3.metric("💡 Street Light", f"{st.session_state.bijli // 20} Jal Rahi")

if st.button("🚗 GAADI GUZRI - Dabao!"):
    st.session_state.gaadi += 1
    st.session_state.bijli += 15
    st.balloons()
    st.success("Dhak! Speed Breaker Daba! Bijli Ban Gayi!")

st.write("---")
st.write("Jitni zyada gaadi, utni zyada bijli!")
st.progress(min(st.session_state.bijli, 100) / 100)

if st.session_state.bijli >= 20:
    st.write("💡💡 Street Light JAL GAYI!")
else:    
    st.write("🌑 Abhi light ke liye gadi chahiye" ")
