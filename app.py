import streamlit as st
import pandas as pd
import time, random

st.set_page_config(page_title="Road Se Bijli - Smart India Project", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stButton>button {background-color: #FF6B00; color: white; font-weight: bold; border-radius: 10px; padding: 12px 25px; border: none; font-size: 16px;}
</style>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("MENU", ["🏠 Home - Company", "📊 LIVE Dashboard", "🧮 Calculator", "⚙️ Technology", "💰 Cost & Fayda", "🛒 Price & Order", "🏢 Investor Ke Liye", "📞 Contact"])
st.sidebar.write("---")
st.sidebar.write("**ROAD SE BIJLI**")
st.sidebar.write("📍 Indore | Made In India")
st.sidebar.write("🎯 Mission: Pure India Ki Sadak Se Bijli")
st.sidebar.success("🔴 LIVE PROJECT - Indore")

if menu == "🏠 Home - Company":
    st.title("⚡ ROAD SE BIJLI")
    st.subheader("India Ki Har Sadak Ab Bijli Banayegi | Indore Se Shuru, Pure India Tak")
    st.write("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Total Bijli Ban Sakti Hai", "1 Cr+ Unit / Din")
    with c2: st.metric("Indore Me Sadak", "2000+ KM")
    with c3: st.metric("Ghar Chal Sakte Hai", "3 Lakh+ Ghar")
    with c4: st.metric("Hamara Target 2027", "100 KM Road")
    st.write("---")
    st.subheader("🎥 Demo Video - Dekho Kaise Bijli Banti Hai")
    st.write("Apna demo video banake yahan daal dena. Abhi ke liye neeche LIVE dekh lo.")
    st.write("YouTube Link Yahan Aayega: Apna demo video upload karke link bhejna, mai yahan laga dungi.")
    st.write("---")
    st.subheader("Hum Kya Karte Hai?")
    st.write("Hum sadak ke neeche sensor lagate hai. Gadi chalti hai -> Sensor dabta hai -> Bijli banti hai -> Battery me store hoti hai -> Raat ko Light jalti hai.")
    col1, col2 = st.columns(2)
    with col1:
        st.success("**🏛️ NAGAR NIGAM KE LIYE**\n\n• 10 KM = 12,000 Unit / Din\n• Saal ki Bachat: Rs 3.5 Crore\n• Smart City Award me help")
    with col2:
        st.info("**🏢 BUILDER KE LIYE**\n\n• Society ki light FREE\n• Flat ki kimat badhegi\n• 'Bijli Wali Society' tag milega")
    st.write("---")
    st.warning("👉 Order karna hai to Left me 🛒 Price & Order pe click karo | Paisa lagana hai to 🏢 Investor pe click karo")

elif menu == "📊 LIVE Dashboard":
    st.title("📊 LIVE Dashboard - Abhi Kitni Bijli Ban Rahi Hai?")
    st.write("Ye demo LIVE data hai - AB Road, Indore se.")
    st.write("---")
    # Live jaisa data
    live_power = random.randint(800, 1250)
    live_cars = random.randint(4000, 6000)
    live_temp = random.randint(28, 35)
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Abhi Bijli Ban Rahi Hai", f"{live_power} Unit")
    with c2: st.metric("Aaj Gadiya Nikli", f"{live_cars}")
    with c3: st.metric("Battery Full", "87%")
    with c4: st.metric("Street Light ON", "520 Light")
    st.write("---")
    st.subheader("Aaj Ka Graph - Har Ghante Bijli")
    df = pd.DataFrame({
        "Time": ["6 AM","8 AM","10 AM","12 PM","2 PM","4 PM","6 PM","8 PM"],
        "Bijli (Unit)": [200, 850, 1100, 1200, 1000, 1150, 900, 400]
    })
    st.bar_chart(df.set_index("Time"))
    st.success("Refresh dabao to naya LIVE data dikhega - Jaise real company ka dashboard hota hai!")
    if st.button("🔄 Refresh LIVE Data"):
        st.rerun()

elif menu == "🧮 Calculator":
    st.title("🧮 Calculator - Apni Sadak Check Karo")
    road = st.selectbox("Sadak Chuno", ["AB Road, Indore", "MG Road, Indore", "Ring Road, Indore", "Bypass, Indore", "Apni Society"])
    data = {"AB Road, Indore": 85000, "MG Road, Indore": 60000, "Ring Road, Indore": 70000, "Bypass, Indore": 50000, "Apni Society": 20000}
    cars = st.number_input("1 Din Me Kitni Gadiya?", value=data[road])
    length = st.slider("Road Ki Lambai (KM)", 1, 20, 1)
    energy = cars * 1200 * 0.00002 * length
    st.success(f"Bijli: {energy:.0f} Unit / Din | Bachat: Rs {int(energy*8):,} / Din | Ghar: {int(energy/8)} Ghar")
    st.bar_chart(pd.DataFrame({"Mahina": ["Jan","Feb","Mar","Apr","May","Jun"], "Bijli": [energy*30]*6}).set_index("Mahina"))

elif menu == "⚙️ Technology":
    st.title("⚙️ Technology - Pura System")
    st.write("Step 1: Gadi Chalti Hai -> Road 2mm Dabta Hai")
    st.write("Step 2: Piezo Sensor Voltage Banata Hai")
    st.write("Step 3: Battery Me Store Hota Hai")
    st.write("Step 4: Raat Ko Street Light, Signal, CCTV Chalta Hai")
    st.write("---")
    st.write("**Sensor:** PZT Crystal | **Life:** 10+ Saal | **Warranty:** 5 Saal | **Waterproof:** Yes | **Load:** Truck Bhi Chalega")

elif menu == "💰 Cost & Fayda":
    st.title("💰 Cost & Fayda")
    km = st.slider("Kitne KM?", 1, 20, 1)
    st.metric("Kharcha (1 Baar)", f"Rs {km*700000:,}")
    st.metric("Bachat / Saal", f"Rs {km*1200*365*8:,}")
    st.success(f"{km} KM me paisa { (km*700000) / (km*1200*8*30):.1f} mahine me vasool!")

elif menu == "🛒 Price & Order":
    st.title("🛒 Price & Order")
    c1, c2, c3 = st.columns(3)
    with c1: st.write("**DEMO PACK**\n\n100 Meter\n\nRs 75,000\n\nSchool Ke Liye")
    with c2: st.write("**SOCIETY PACK ⭐**\n\n1 KM\n\nRs 7,00,000\n\nBuilder Ke Liye")
    with c3: st.write("**CITY PACK**\n\n10 KM\n\nPrice: Baat Karke\n\nNagar Nigam Ke Liye")
    st.write("---")
    name = st.text_input("Naam / Company Ka Naam *")
    phone = st.text_input("Mobile Number *")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam", "Builder / Society", "Investor", "School"])
    pack = st.selectbox("Pack", ["Demo Pack - Rs 75,000", "Society Pack - Rs 7,00,000", "City Pack"])
    if st.button("✅ ORDER BHEJO"):
        if name=="" or phone=="": st.warning("Naam aur Number likh do!")
        else: st.success(f"Thanks {name}! Order mil gaya. Hum {phone} pe call karenge."); st.balloons()

elif menu == "🏢 Investor Ke Liye":
    st.title("🏢 Investor Ke Liye - Paise Lagao, Paisa Kamao")
    st.write("Ye project ab startup ban raha hai. Jo isme pehle paisa lagayega, usko sabse zyada fayda hoga.")
    st.write("---")
    st.subheader("Kyun Invest Karein?")
    st.write("• Indore me hi 2000 KM sadak hai - Market: Rs 140 Crore sirf Indore me")
    st.write("• Pure India me 60 Lakh KM sadak hai - Market: Unlimited")
    st.write("• Sarkar Smart City pe paisa de rahi hai")
    st.write("• 1 KM me 3 Mahine me paisa vasool")
    st.write("---")
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Chahiye (Shuru Ke Liye)", "Rs 10 Lakh")
    with c2: st.metric("1 Saal Me Target", "10 KM Road")
    with c3: st.metric("1 Saal Me Profit", "Rs 2.8 Crore")
    st.write("---")
    st.subheader("Investor Form")
    name = st.text_input("Investor Ka Naam")
    phone2 = st.text_input("Mobile Number")
    amt = st.selectbox("Kitna Invest Karna Hai?", ["Rs 1 Lakh", "Rs 5 Lakh", "Rs 10 Lakh", "Rs 25 Lakh +"])
    if st.button("Invest Karna Hai - Baat Karo"):
        if name=="": st.warning("Naam likh do!")
        else: st.success(f"Thanks {name}! Hum {phone2} pe baat karenge {amt} ke liye.")

elif menu == "📞 Contact":
    st.title("📞 Contact")
    st.write("**Project By: Divya Chouhan, Indore**")
    st.write("**Mission: Har Sadak Se Bijli**")
    name = st.text_input("Tumhara Naam")
    msg = st.text_area("Message")
    if st.button("Bhej Do"):
        if name=="": st.warning("Naam likh do!")
        else: st.success(f"Thanks {name}! Message mil gaya.")
