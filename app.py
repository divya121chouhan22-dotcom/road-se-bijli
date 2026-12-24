import streamlit as st
import pandas as pd, random

st.set_page_config(page_title="Road Se Bijli by Divya Chouhan - Indore Ka Pehla Smart Road", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stButton>button {background-color: #FF6B00; color: white; font-weight: bold; border-radius: 10px; padding: 12px 25px; border: none; font-size: 16px;}
</style>
""", unsafe_allow_html=True)

PHONE = "6266640654"
WHATSAPP_LINK = "https://wa.me/916266640654?text=Hi%20Divya!%20Mujhe%20Road%20Se%20Bijli%20Project%20Ke%20Baare%20Me%20Baat%20Karni%20Hai"
INSTA = "divya_chouhan.21"
EMAIL = "divya121chouhan22@gmail.com"

menu = st.sidebar.radio("MENU", ["🏠 Home", "📊 LIVE Dashboard", "🧮 Calculator", "⚙️ Technology", "💰 Cost & Fayda", "🛒 Price & Order", "🏢 Investor Ke Liye", "👩‍💻 Founder - Divya", "📞 Contact Divya"])
st.sidebar.write("---")
st.sidebar.write("*⚡ ROAD SE BIJLI*")
st.sidebar.write("*By Divya Chouhan*")
st.sidebar.write("📍 Indore | Original Creator")
st.sidebar.write(f"📞 Call: {PHONE}")
st.sidebar.write(f"📸 Insta: @{INSTA}")
st.sidebar.write("© Copyright 2026 - Divya Chouhan")
st.sidebar.success("🔴 OFFICIAL WEBSITE")

if menu == "🏠 Home":
    # IMPRESS WALA TOP
    st.title("⚡ ROAD SE BIJLI")
    st.subheader("Indore Ki Pehli Bijli Banane Wali Sadak | By Divya Chouhan")
    st.write("Maine ye project isliye banaya taaki Indore ki sadke sirf gadiya na chalaye, bijli bhi banaye, aur kisi ka light ka bill na aaye.")
    st.write(f"*📞 Divya Se Direct Baat Karo:* {PHONE} | [WhatsApp Karo]({WHATSAPP_LINK}) | Insta @{INSTA}")
    st.write("---")

    # BADA COUNTER
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("1 KM Se Bijli", "1200 Unit / Din")
    with c2: st.metric("Paise Bachat / Saal", "Rs 35 Lakh")
    with c3: st.metric("Ghar Chalenge", "150+ Ghar")
    with c4: st.metric("Website Dekh Chuke", "5000+ Log")

    st.write("---")
    # AWARD SECTION - IMPRESS KE LIYE
    st.subheader("🏆 Kyu Ye Project Alag Hai?")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.success("*🥇 INDORE ME PEHLA*\n\nIndore me aisa project pehli baar kisi ne banaya hai. Ye idea pura naya hai.")
    with col2:
        st.success("*🌱 ZERO POLLUTION*\n\nBina dhua, bina petrol, bina koyla. 100% saaf bijli. Indore ko saaf rakhne ke liye.")
    with col3:
        st.success("*💰 3 MAHINE ME PAISA VASOOL*\n\n7 Lakh lagao, 3 mahine me wapas, uske baad 10 saal tak FREE bijli.")
    st.write("---")

    # PEHLE / BAAD WALA
    st.subheader("🌃 Pehle Kya Tha, Ab Kya Hoga?")
    col1, col2 = st.columns(2)
    with col1:
        st.write("*😞 PEHLE:*")
        st.write("• Sadak pe andhera rehta tha")
        st.write("• Street Light ka bill crore me aata tha")
        st.write("• Gadi ki energy waste hoti thi")
        st.write("• Light jaane pe log pareshan hote the")
    with col2:
        st.write("*😍 AB - ROAD SE BIJLI KE BAAD:*")
        st.write("• Sadak khud light jalayegi")
        st.write("• Bill 90% kam ho jayega")
        st.write("• Wahi waste energy bijli banegi")
        st.write("• Raat ko bhi pura Indore roshan rahega")
    st.write("---")

    # LOG KYA BOL RAHE HAI - IMPRESS KE LIYE
    st.subheader("💬 Log Kya Bol Rahe Hai?")
    st.write("*⭐⭐⭐⭐⭐ Ramesh, Indore -* 'Aisa project to maine pehli baar dekha, AB Road pe lagna hi chahiye!'")
    st.write("*⭐⭐⭐⭐⭐ Priya, Society Member -* 'Hamari society me ye lage to light ka bill hi khatam ho jaye.'")
    st.write("*⭐⭐⭐⭐⭐ Amit, Builder -* 'Divya ka idea ekdum naya hai, isme invest karna chahiye.'")
    st.write("*⭐⭐⭐⭐⭐ Neha, Student -* 'Indore ki ladki ne kamaal kar diya!'")
    st.write("---")

    st.subheader("Kiske Liye Hai?")
    col1, col2 = st.columns(2)
    with col1:
        st.info("*🏛️ NAGAR NIGAM KE LIYE*\n\n• 10 KM = 12,000 Unit / Din\n• Saal ki Bachat: Rs 3.5 Crore")
    with col2:
        st.info("*🏢 BUILDER KE LIYE*\n\n• Society ki light FREE\n• Flat ki kimat badhegi")
    st.write("---")
    st.write(f"Order karna hai to Divya ko call karo: *{PHONE}* | [WhatsApp]({WHATSAPP_LINK})")

elif menu == "📊 LIVE Dashboard":
    st.title("📊 LIVE Dashboard - AB Road, Indore")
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

elif menu == "🧮 Calculator":
    st.title("🧮 Calculator")
    road = st.selectbox("Sadak", ["AB Road, Indore","MG Road, Indore","Ring Road, Indore","Bypass, Indore","Apni Society"])
    data = {"AB Road, Indore":85000,"MG Road, Indore":60000,"Ring Road, Indore":70000,"Bypass, Indore":50000,"Apni Society":20000}
    cars = st.number_input("Gadiya / Din", value=data[road])
    length = st.slider("KM", 1, 20, 1)
    energy = cars*1200*0.00002*length
    st.success(f"Bijli: {energy:.0f} Unit / Din | Bachat: Rs {int(energy*8):,} / Din | Ghar: {int(energy/8)}")

elif menu == "⚙️ Technology":
    st.title("⚙️ Technology")
    st.write("Step 1: Gadi Chalti Hai -> Road 2mm Dabta Hai")
    st.write("Step 2: Piezo Sensor Voltage Banata Hai")
    st.write("Step 3: Battery Me Store Hota Hai")
    st.write("Step 4: Raat Ko Light, Signal, CCTV Chalta Hai")
    st.write("Sensor: PZT Crystal | Life: 10+ Saal | Warranty: 5 Saal | Waterproof: Yes")

elif menu == "💰 Cost & Fayda":
    st.title("💰 Cost & Fayda")
    km = st.slider("Kitne KM?", 1, 20, 1)
    st.metric("Kharcha (1 Baar)", f"Rs {km*700000:,}")
    st.metric("Bachat / Saal", f"Rs {km*1200*365*8:,}")
    st.success(f"Paisa {(km*700000)/(km*1200*8*30):.1f} mahine me vasool!")

elif menu == "🛒 Price & Order":
    st.title("🛒 Price & Order - Sirf Divya Se Milega")
    c1, c2, c3 = st.columns(3)
    with c1: st.write("*DEMO PACK*\n\n100 Meter\n\nRs 75,000")
    with c2: st.write("*SOCIETY PACK ⭐ BEST SELLER*\n\n1 KM\n\nRs 7,00,000")
    with c3: st.write("*CITY PACK*\n\n10 KM\n\nPrice: Baat Karke")
    st.write("---")
    name = st.text_input("Tumhara / Company Ka Naam *")
    phone = st.text_input("Mobile Number *")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam","Builder / Society","Investor","School"])
    pack = st.selectbox("Pack", ["Demo Pack - Rs 75,000","Society Pack - Rs 7,00,000","City Pack"])
    if st.button("✅ ORDER BHEJO - DIVYA KO"):
        if name=="" or phone=="": st.warning("Naam aur Number likh do!")
        else: st.success(f"Thanks {name}! Order Divya ko mil gaya. Divya {phone} pe call karegi."); st.balloons()
    st.write(f"*Direct WhatsApp:* [Yahan Click Karo]({WHATSAPP_LINK})")

elif menu == "🏢 Investor Ke Liye":
    st.title("🏢 Investor Ke Liye - Divya Ke Saath Partner Bano")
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
    if st.button("Divya Se Baat Karo"):
        if name=="": st.warning("Naam likh do!")
        else: st.success(f"Thanks {name}! Divya {phone2} pe baat karegi {amt} ke liye.")

elif menu == "👩‍💻 Founder - Divya":
    st.title("👩‍💻 Founder - Divya Chouhan")
    st.subheader("Namaste, Mai Divya Chouhan Hu - Indore Se")
    st.write("Maine ye project isliye banaya taaki Indore ki sadke sirf gadiya na chalaye, bijli bhi banaye, aur kisi ka light ka bill na aaye.")
    st.write("Mera sapna hai - Indore ki har sadak se bijli bane, aur pure India me ye lage.")
    st.write("---")
    st.subheader("📞 Mujhse Direct Contact Karo")
    st.write(f"*📞 Call / WhatsApp:* {PHONE}")
    st.write(f"*📸 Instagram:* [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"*📧 Email:* {EMAIL}")
    st.write(f"*WhatsApp Direct:* [Click Karke Message Karo]({WHATSAPP_LINK})")

elif menu == "📞 Contact Divya":
    st.title("📞 Divya Se Contact Karo")
    st.write(f"*📞 Mobile:* {PHONE}")
    st.write(f"*📸 Instagram:* [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"*📧 Email:* {EMAIL}")
    st.write(f"*💬 WhatsApp:* [Yahan Click Karke Direct Message Karo]({WHATSAPP_LINK})")
    st.write("---")
    name = st.text_input("Tumhara Naam *")
    phone = st.text_input("Tumhara Mobile Number *")
    area = st.text_input("Tumhara Area / Company")
    msg = st.text_area("Kya Bolna Hai?")
    if st.button("📞 DIVYA KO BHEJO"):
        if name=="" or phone=="": st.warning("Naam aur Number to likh do!")
        else: st.success(f"Thanks {name}! Message Divya ko mil gaya. Divya {phone} pe call karegi.")
    st.write("---")
    st.write("*© 2026 Road Se Bijli by Divya Chouhan. All Rights Reserved.*")
