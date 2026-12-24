import streamlit as st
import pandas as pd, random, requests, urllib.parse

st.set_page_config(page_title="Road Se Bijli - Divya Chouhan, Indore", page_icon="⚡", layout="wide")

PHONE = "6266640654"
INSTA = "divya_chouhan.21"
EMAIL = "divya121chouhan22@gmail.com"

menu = st.sidebar.radio("MENU", ["🏠 Home", "📊 Demo Dashboard", "🧮 Calculator", "⚙️ Kaise Kaam Karega?", "💰 Kharcha Kitna?", "🛒 Price & Order", "🏢 Investor Ke Liye", "👩‍💻 Founder - Divya", "📞 Contact Divya"])
st.sidebar.write("---")
st.sidebar.write("**⚡ ROAD SE BIJLI**")
st.sidebar.write("**By Divya Chouhan**")
st.sidebar.write("📍 Indore")
st.sidebar.write(f"📞 Call: {PHONE}")
st.sidebar.write(f"📸 Insta: @{INSTA}")

if menu == "🏠 Home":
    st.title("⚡ ROAD SE BIJLI")
    st.write("**Ek Idea - Jisme Sadak Se Bijli Banegi | Indore Se Shuru**")

    # --- LIVE ENTRY - JO BHI DEKHEGA USKA MSG DIVYA KO JAYEGA ---
    st.write("---")
    st.subheader("👋 Pehle Apna Naam Batao, Fir Website Dekho")
    st.write("Taki Divya ko pata chale kaun-kaun uska project dekh raha hai.")
    
    # Live views counter
    try:
        r = requests.get("https://api.countapi.xyz/hit/divya-road-se-bijli-2026/visits", timeout=3)
        views = r.json().get("value", 0)
    except:
        views = "100+"
    st.write(f"👀 **Ab tak {views} logo ne ye website dekhi hai**")

    v_name = st.text_input("Tumhara Naam *")
    v_city = st.text_input("Tumhara Sheher / Area")
    v_msg = st.text_area("Divya Ke Liye Koi Msg? (Optional)")

    if st.button("✅ WEBSITE DEKHO + DIVYA KO MSG BHEJO"):
        if v_name == "":
            st.warning("Naam to likh do!")
        else:
            # WhatsApp msg banega
            text = f"Hi Divya! Mai {v_name} hu, {v_city} se. Maine tumhari Road Se Bijli wali website dekhi, mujhe achhi lagi. {v_msg}"
            link = "https://wa.me/916266640654?text=" + urllib.parse.quote(text)
            st.success(f"Thanks {v_name}! Ab neeche wale button pe click karke bhej do, Divya ko direct msg chala jayega!")
            st.markdown(f"[📲 **CLICK KARKE DIVYA KO WHATSAPP PE MSG BHEJO**]({link})")
            st.balloons()
            st.session_state["entered"] = True

    st.write("---")
    # Agar naam likh diya to hi aage ka dikhega, warna upar wala hi dikhega
    if st.session_state.get("entered"):
        st.write("Namaste, mai Divya Chouhan hu, Indore se. Ye mera idea hai, abhi mai ispe kaam kar rahi hu.")
        st.warning("⚠️ Note: Ye abhi ek Idea / Concept Project hai. Abhi sadak pe laga nahi hai, ispe kaam chal raha hai. Jo number niche diye hai wo andaza hai.")
        st.write("---")
        st.subheader("💡 Idea Kya Hai?")
        st.write("Jab gadi sadak pe chalti hai, to sadak halki si dabti hai. Agar sadak ke neeche sensor laga de, to wahi dabne wali energy bijli ban jayegi. Wahi bijli raat ko street light, signal aur CCTV me kaam aayegi.")
        st.write("---")
        st.subheader("🎯 Isse Kya Fayda Hoga?")
        col1, col2, col3 = st.columns(3)
        with col1: st.info("**🌱 Saaf Bijli**\n\nBina dhua, bina petrol. Sadak se hi bijli banegi.")
        with col2: st.info("**💡 Raat Ko Roshni**\n\nStreet light ke liye alag se bijli nahi leni padegi.")
        with col3: st.info("**💰 Bill Kam**\n\nNagar Nigam ka light ka kharcha kam ho sakta hai.")
        st.write("---")
        st.subheader("📍 Abhi Kahan Tak Pahuncha Project?")
        st.write("✅ Idea ready hai")
        st.write("✅ Website ban gayi hai")
        st.write("🔄 Abhi chhota demo model banane pe kaam chal raha hai")
        st.write("⏳ Uske baad 100 meter pe test karna hai")
        st.write(f"Agar idea achha laga to Divya se baat karo: **{PHONE}**")
    else:
        st.info("👆 Upar naam likh ke button dabao, fir pura project dikhega.")

elif menu == "📊 Demo Dashboard":
    st.title("📊 Demo Dashboard - Ye Asli Data Nahi Hai, Sirf Samajhne Ke Liye Hai")
    live_power = random.randint(800, 1250)
    live_cars = random.randint(4000, 6000)
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Andaza Bijli", f"{live_power} Unit")
    with c2: st.metric("Andaza Gadiya", f"{live_cars}")
    with c3: st.metric("Battery (Demo)", "87%")
    with c4: st.metric("Light (Demo)", "520 Light")
    df = pd.DataFrame({"Time": ["6 AM","8 AM","10 AM","12 PM","2 PM","4 PM","6 PM","8 PM"], "Bijli": [200,850,1100,1200,1000,1150,900,400]})
    st.bar_chart(df.set_index("Time"))
    if st.button("🔄 Refresh"): st.rerun()

elif menu == "🧮 Calculator":
    st.title("🧮 Calculator - Andaza Lagao")
    road = st.selectbox("Sadak", ["AB Road, Indore","MG Road, Indore","Ring Road, Indore","Bypass, Indore","Apni Society"])
    data = {"AB Road, Indore":85000,"MG Road, Indore":60000,"Ring Road, Indore":70000,"Bypass, Indore":50000,"Apni Society":20000}
    cars = st.number_input("Gadiya / Din (Andaza)", value=data[road])
    length = st.slider("KM", 1, 20, 1)
    energy = cars*1200*0.00002*length
    st.success(f"Andaza Bijli: {energy:.0f} Unit / Din | Andaza Bachat: Rs {int(energy*8):,} / Din")

elif menu == "⚙️ Kaise Kaam Karega?":
    st.title("⚙️ Kaise Kaam Karega?")
    st.write("Step 1: Gadi Chalti Hai -> Road Halka Dabta Hai")
    st.write("Step 2: Neeche Laga Sensor Voltage Banata Hai")
    st.write("Step 3: Battery Me Store Hota Hai")
    st.write("Step 4: Raat Ko Light, Signal, CCTV Chalta Hai")

elif menu == "💰 Kharcha Kitna?":
    st.title("💰 Kharcha Kitna? - Andaza")
    km = st.slider("Kitne KM?", 1, 20, 1)
    st.metric("Andaza Kharcha (1 Baar)", f"Rs {km*700000:,}")
    st.metric("Andaza Bachat / Saal", f"Rs {km*1200*365*8:,}")

elif menu == "🛒 Price & Order":
    st.title("🛒 Price & Order")
    st.warning("Abhi order pe kaam shuru nahi hua hai. Pehle demo test hoga, uske baad hi order liya jayega.")
    name = st.text_input("Tumhara / Company Ka Naam *")
    phone = st.text_input("Mobile Number *")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam","Builder / Society","Investor","School","Bas Idea Pasand Aaya"])
    if st.button("✅ DIVYA KO BHEJO"):
        if name=="" or phone=="": st.warning("Naam aur Number likh do!")
        else:
            text2 = f"Hi Divya! Mai {name} hu, {typ} se, mujhe {phone} pe baat karni hai Road Se Bijli ke liye."
            link2 = "https://wa.me/916266640654?text=" + urllib.parse.quote(text2)
            st.success(f"Thanks {name}! Ab neeche click karke WhatsApp pe bhej do.")
            st.markdown(f"[📲 **DIVYA KO WHATSAPP KARO**]({link2})")

elif menu == "🏢 Investor Ke Liye":
    st.title("🏢 Investor Ke Liye")
    st.write("Ye abhi shuruati stage pe hai. Agar aapko idea me dum lagta hai to baat kar sakte hai.")
    name = st.text_input("Investor Ka Naam")
    phone2 = st.text_input("Mobile Number")
    if st.button("Divya Se Baat Karo"):
        if name=="": st.warning("Naam likh do!")
        else: st.success(f"Thanks {name}! Divya {phone2} pe baat karegi.")

elif menu == "👩‍💻 Founder - Divya":
    st.title("👩‍💻 Founder - Divya Chouhan")
    st.write("Maine ye idea isliye socha kyuki Indore ki sadko pe din bhar hazaro gadiya chalti hai, aur unki energy waste ho jati hai.")
    st.write(f"**📞 Call / WhatsApp:** {PHONE}")
    st.write(f"**📸 Instagram:** [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"**📧 Email:** {EMAIL}")

elif menu == "📞 Contact Divya":
    st.title("📞 Divya Se Contact Karo")
    st.write(f"**📞 Mobile:** {PHONE}")
    st.write(f"**📸 Instagram:** [@{INSTA}](https://instagram.com/{INSTA})")
    st.write(f"**📧 Email:** {EMAIL}")
    name = st.text_input("Tumhara Naam *")
    phone = st.text_input("Tumhara Mobile Number *")
    msg = st.text_area("Kya Bolna Hai?")
    if st.button("📞 DIVYA KO BHEJO"):
        if name=="" or phone=="": st.warning("Naam aur Number to likh do!")
        else:
            text3 = f"Hi Divya! Mai {name} hu, {phone} se. {msg}"
            link3 = "https://wa.me/916266640654?text=" + urllib.parse.quote(text3)
            st.success(f"Thanks {name}! Ab neeche click karke WhatsApp pe bhej do.")
            st.markdown(f"[📲 **WHATSAPP PE BHEJO**]({link3})")
    st.write("**© 2026 Road Se Bijli by Divya Chouhan.**")
