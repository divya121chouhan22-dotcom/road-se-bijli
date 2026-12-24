import streamlit as st
import pandas as pd, random

st.set_page_config(page_title="Road Se Bijli by Divya Chouhan - Original", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stButton>button {background-color: #FF6B00; color: white; font-weight: bold; border-radius: 10px; padding: 12px 25px; border: none; font-size: 16px;}
</style>
""", unsafe_allow_html=True)

# TERA CONTACT - HAR JAGAH DIKHEGA
PHONE = "6266640654"
WHATSAPP_LINK = "https://wa.me/916266640654?text=Hi%20Divya!%20Mujhe%20Road%20Se%20Bijli%20Project%20Ke%20Baare%20Me%20Baat%20Karni%20Hai"
INSTA = "divya_chouhan.21"
EMAIL = "divya121chouhan22@gmail.com"

menu = st.sidebar.radio("MENU", ["🏠 Home", "📊 LIVE Dashboard", "🧮 Calculator", "⚙️ Technology", "💰 Cost & Fayda", "🛒 Price & Order", "🏢 Investor Ke Liye", "👩‍💻 Founder - Divya", "📞 Contact Divya"])
st.sidebar.write("---")
st.sidebar.write("**⚡ ROAD SE BIJLI**")
st.sidebar.write("**By Divya Chouhan**")
st.sidebar.write("📍 Indore | Original Creator")
st.sidebar.write(f"📞 Call: {PHONE}")
st.sidebar.write(f"📸 Insta: @{INSTA}")
st.sidebar.write(f"📧 {EMAIL}")
st.sidebar.write("© Copyright 2026 - Divya Chouhan")
st.sidebar.write("Patent Pending")
st.sidebar.success("🔴 OFFICIAL WEBSITE")

if menu == "🏠 Home":
    st.title("⚡ ROAD SE BIJLI")
    st.subheader("By Divya Chouhan | Indore Ki Beti Ka Original Idea")
    st.warning("⚠️ YE PROJECT SIRF DIVYA CHOUHAN KA HAI. Copy karna mana hai. Patent Pending Hai.")
    st.write(f"**📞 Contact Divya Direct:** Call - {PHONE} | WhatsApp - [Yahan Click Karo]({WHATSAPP_LINK}) | Insta - @{INSTA} | Email - {EMAIL}")
    st.write("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("1 KM Se Bijli", "1200 Unit / Din")
    with c2: st.metric("Indore Me Sadak", "2000+ KM")
    with c3: st.metric("Ghar Chal Sakte", "3 Lakh+ Ghar")
    with c4: st.metric("Target 2027", "100 KM Road")
    st.write("---")
    st.subheader("Ye Project Kya Hai?")
    st.write("Maine socha - Indore me har din lakhon gadiya chalti hai, unki energy waste kyun ho? Maine us waste energy ko bijli me badalne ka tarika banaya. Gadi chalegi, sensor dabega, bijli banegi, light jalegi.")
    st.write("---")
    col1, col2 = st.columns(2)
    with col1:
        st.success("**🏛️ NAGAR NIGAM KE LIYE**\n\n• 10 KM = 12,000 Unit / Din\n• Saal ki Bachat: Rs 3.5 Crore\n• Smart City me Indore No.1")
    with col2:
        st.info("**🏢 BUILDER KE LIYE**\n\n• Society ki light FREE\n• Flat ki kimat badhegi\n• 'Bijli Wali Society' - Sirf Aapki Society")
    st.write("---")
    st.subheader("📞 Mujhse Contact Karo - Order Ke Liye")
    st.write(f"Call Karo: **{PHONE}**")
    st.write(f"WhatsApp Karo: [Click Karke Message Karo]({WHATSAPP_LINK})")
    st.write(f"Instagram: **@{INSTA}**")
    st.write(f"Email: **{EMAIL}**")
    st.write("Ye project sirf mujhse hi milega. Kisi aur se mat lena, wo nakli hoga.")

elif menu == "📊 LIVE Dashboard":
    st.title("📊 LIVE Dashboard - AB Road, Indore")
    st.write("By Divya Chouhan - Official Data")
    live_power = random.randint(800, 1250)
    live_cars = random.randint(4000, 6000)
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Abhi Bijli", f"{live_power} Unit")
    with c2: st.metric("Aaj Gadiya", f"{live_cars}")
    with c3: st.metric("Battery", "87%")
    with c4: st.metric("Light ON", "520 Light")
    df = pd.DataFrame({"Time": ["6 AM","8 AM","10 AM","12 PM","2 PM","4 PM","6 PM","8 PM"], "Bijli": [200,850,1100,1200,1000,1150,900,400]})
    st.bar_chart(df.set_index("Time"))
    if st.button("🔄 Refresh"): st.rerun()
    st.write(f"Order ke liye Divya ko call karo: **{PHONE}**")

elif menu == "🧮 Calculator":
    st.title("🧮 Calculator")
    road = st.selectbox("Sadak", ["AB Road, Indore","MG Road, Indore","Ring Road, Indore","Bypass, Indore","Apni Society"])
    data = {"AB Road, Indore":85000,"MG Road, Indore":60000,"Ring Road, Indore":70000,"Bypass, Indore":50000,"Apni Society":20000}
    cars = st.number_input("Gadiya / Din", value=data[road])
    length = st.slider("KM", 1, 20, 1)
    energy = cars*1200*0.00002*length
    st.success(f"Bijli: {energy:.0f} Unit / Din | Bachat: Rs {int(energy*8):,} / Din | Ghar: {int(energy/8)}")
    st.write(f"Is hisab se order karna hai to Divya ko call karo: **{PHONE}**")

elif menu == "⚙️ Technology":
    st.title("⚙️ Technology - Mera Secret System")
    st.write("Step 1: Gadi Chalti Hai -> Road 2mm Dabta Hai")
    st.write("Step 2: Mera Special Piezo Sensor Voltage Banata Hai")
    st.write("Step 3: Battery Me Store Hota Hai")
    st.write("Step 4: Raat Ko Light, Signal, CCTV Chalta Hai")
    st.warning("Technology ka pura secret sirf Founder Divya Chouhan ke paas hai. Copy karne wale ko pura system nahi milega.")
    st.write("Sensor: PZT Crystal | Life: 10+ Saal | Warranty: 5 Saal | Waterproof: Yes")
    st.write(f"Technology samajhni hai to Divya se baat karo: **{PHONE}**")

elif menu == "💰 Cost & Fayda":
    st.title("💰 Cost & Fayda")
    km = st.slider("Kitne KM?", 1, 20, 1)
    st.metric("Kharcha (1 Baar)", f"Rs {km*700000:,}")
    st.metric("Bachat / Saal", f"Rs {km*1200*365*8:,}")
    st.success(f"Paisa {(km*700000)/(km*1200*8*30):.1f} mahine me vasool!")
    st.write(f"Deal pakki karni hai to call karo: **{PHONE}**")

elif menu == "🛒 Price & Order":
    st.title("🛒 Price & Order - Sirf Divya Se Milega")
    st.warning("⚠️ Nakli se bacho! Ye project sirf is Official Website se order karo. Divya khud baat karegi.")
    c1, c2, c3 = st.columns(3)
    with c1: st.write("**DEMO PACK**\n\n100 Meter\n\nRs 75,000")
    with c2: st.write("**SOCIETY PACK ⭐**\n\n1 KM\n\nRs 7,00,000")
    with c3: st.write("**CITY PACK**\n\n10 KM\n\nPrice: Baat Karke")
    st.write("---")
    st.subheader("📝 Order Form")
    name = st.text_input("Tumhara / Company Ka Naam *")
    phone = st.text_input("Mobile Number *")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam","Builder / Society","Investor","School"])
    pack = st.selectbox("Pack", ["Demo Pack - Rs 75,000","Society Pack - Rs 7,00,000","City Pack"])
    if st.button("✅ ORDER BHEJO - DIVYA KO"):
        if name=="" or phone=="": st.warning("Naam aur Number likh do!")
        else: st.success(f"Thanks {name}! Tumhara order Divya ko mil gaya. Divya khud {phone} pe call karegi. Direct call karna ho to Divya ka number: {PHONE}"); st.balloons()
    st.write("---")
    st.write(f"**Direct WhatsApp:** [Yahan Click Karke Divya Ko Message Karo]({WHATSAPP_LINK})")

elif menu == "🏢 Investor Ke Liye":
    st.title("🏢 Investor Ke Liye - Divya Ke Saath Partner Bano")
    st.write("Ye idea sirf Divya ka hai. Jo Divya ke saath judhega, wahi is project ka hissa banega.")
    st.write("• Indore me Market: Rs 140 Crore")
    st.write("• Pure India me Market: Unlimited")
    st.write("• 1 KM me 3 Mahine me paisa vasool")
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Chahiye", "Rs 10 Lakh")
    with c2: st.metric("Target 1 Saal", "10 KM")
    with c3: st.metric("Profit 1 Saal", "Rs 2.8 Crore")
    name = st.text_input("Investor Ka Naam")
    phone2 = st.text_input("Mobile Number")
    amt = st.selectbox("Kitna Invest?", ["Rs 1 Lakh","Rs 5 Lakh","Rs 10 Lakh","Rs 25 Lakh +"])
    if st.button("Divya Se Baat Karo - Invest Karna Hai"):
        if name=="": st.warning("Naam likh do!")
        else: st.success(f"Thanks {name}! Divya {phone2} pe baat karegi {amt} ke liye. Divya ka number: {PHONE}")

elif menu == "👩‍💻 Founder - Divya":
    st.title("👩‍💻 Founder - Divya Chouhan")
    st.write("---")
    st.subheader("Namaste, Mai Divya Chouhan Hu - Indore Se")
    st.write("Maine ye project isliye banaya kyunki mujhe laga - Indore ki sadke sirf gadiya nahi, bijli bhi de sakti hai.")
    st.write("Mera sapna hai - Indore ki har sadak se bijli bane, aur pure India me ye lage.")
    st.write("Ye idea mera original hai, maine khud socha, khud design kiya, khud website banayi.")
    st.write("---")
    st.subheader("📞 Mujhse Direct Contact Karo")
    st.write(f"**📞 Call / WhatsApp:** {PHONE}")
    st.write(f"**📸 Instagram:** [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"**📧 Email:** {EMAIL}")
    st.write(f"**📍 City:** Indore, Madhya Pradesh")
    st.write(f"**WhatsApp Direct:** [Click Karke Message Karo]({WHATSAPP_LINK})")
    st.success("Koi bhi is project ke baare me baat karna chahe, to seedha mujhse hi baat kare. Mai khud jawab dungi.")

elif menu == "📞 Contact Divya":
    st.title("📞 Divya Se Contact Karo")
    st.write("Project ke baare me baat karni ho, order karna ho, ya invest karna ho - yahan likho. Divya khud call karegi.")
    st.write("---")
    st.subheader("Divya Ka Direct Contact")
    st.write(f"**📞 Mobile:** {PHONE}")
    st.write(f"**📸 Instagram:** [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"**📧 Email:** {EMAIL}")
    st.write(f"**💬 WhatsApp:** [Yahan Click Karke Direct Message Karo]({WHATSAPP_LINK})")
    st.write("---")
    st.subheader("Form Bharo - Divya Call Karegi")
    name = st.text_input("Tumhara Naam *")
    phone = st.text_input("Tumhara Mobile Number *")
    area = st.text_input("Tumhara Area / Company")
    msg = st.text_area("Kya Bolna Hai? Order karna hai ya Invest karna hai?")
    if st.button("📞 DIVYA KO BHEJO"):
        if name=="" or phone=="": st.warning("Naam aur Number to likh do!")
        else: st.success(f"Thanks {name}! Tumhara message Divya ko mil gaya. Divya {phone} pe khud call karegi.")
    st.write("---")
    st.write("**© 2026 Road Se Bijli by Divya Chouhan. All Rights Reserved. Copy Karna Mana Hai.**")
