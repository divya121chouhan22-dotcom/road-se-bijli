import streamlit as st
import pandas as pd

st.set_page_config(page_title="Road Se Bijli - Indore | Smart Road Energy", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.main {background-color: #f8f9fa;}
h1 {color: #0B3D2E;}
.stButton>button {background-color: #FF6B00; color: white; font-weight: bold; border-radius: 10px; padding: 10px 25px; border: none;}
</style>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("MENU", ["🏠 Home", "🧮 Live Calculator", "⚙️ Kaise Kaam Karta Hai", "💰 Cost aur Fayda", "🛒 Price & Order", "❓ FAQ", "📞 Contact"])
st.sidebar.write("---")
st.sidebar.write("**Road Se Bijli**")
st.sidebar.write("📍 Indore, Madhya Pradesh")
st.sidebar.write("🎯 For: Nagar Nigam & Builders")
st.sidebar.success("3 Mahine Me Paisa Vasool!")

if menu == "🏠 Home":
    st.title("⚡ Road Se Bijli")
    st.subheader("Gadi Chalegi, To Light Jalegi | Indore Ka Smart Road Project")
    st.write("Indore me har din 25 Lakh se zyada gadiya chalti hai. Unki energy abhi waste ho rahi hai. Hum us waste energy ko bijli me badal rahe hai.")
    st.write("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("1 KM Se Bijli", "1200 Unit / Din")
    with c2: st.metric("Ghar Chalenge", "150+ Ghar")
    with c3: st.metric("Paise Bachat / Saal", "Rs 35 Lakh")
    with c4: st.metric("Paisa Vasool", "Sirf 3 Mahine")
    st.write("---")
    st.subheader("Kiske Liye Hai?")
    col1, col2 = st.columns(2)
    with col1:
        st.success("**🏛️ NAGAR NIGAM KE LIYE**")
        st.write("• Street Light ka bill 90% kam")
        st.write("• Signal aur CCTV free me chalenge")
        st.write("• Smart City me naam hoga")
        st.write("• 10 KM = 12,000 Unit / Din")
    with col2:
        st.info("**🏢 BUILDER / SOCIETY KE LIYE**")
        st.write("• Society ki common light FREE")
        st.write("• Lift + Parking Light FREE")
        st.write("• Flat bechne me bada point - 'Bijli Wali Society'")
        st.write("• 1 KM = 150 Ghar ka fayda")
    st.write("---")
    st.subheader("Indore Me Kahan Lagayenge?")
    st.write("1. **AB Road** - Sabse zyada gadiya - 85,000 / Din")
    st.write("2. **Ring Road** - 70,000 / Din")
    st.write("3. **MG Road** - 60,000 / Din")
    st.write("4. **Bypass** - Truck se sabse zyada bijli")
    st.warning("👉 Order karne ke liye Left me **Price & Order** pe click karo")

elif menu == "🧮 Live Calculator":
    st.title("🧮 Live Calculator - Apni Sadak Check Karo")
    st.write("Nagar Nigam ya Builder apni sadak ka data daal ke dekhe kitni bijli banegi.")
    road = st.selectbox("Sadak Chuno", ["AB Road, Indore", "MG Road, Indore", "Ring Road, Indore", "Bypass, Indore", "Apni Society / Sadak"])
    data = {"AB Road, Indore": 85000, "MG Road, Indore": 60000, "Ring Road, Indore": 70000, "Bypass, Indore": 50000, "Apni Society / Sadak": 20000}
    cars = st.number_input("1 Din Me Kitni Gadiya?", value=data[road])
    weight = st.slider("Gadi Ka Average Weight (kg)", 100, 5000, 1200)
    length = st.slider("Road Ki Lambai (KM)", 1, 20, 1)
    price = st.number_input("Bijli Ka Rate (Rs / Unit)", value=8)
    energy = cars * weight * 0.00002 * length
    homes = int(energy / 8)
    saving_day = int(energy * price)
    saving_year = saving_day * 365
    cost = length * 700000
    months = cost / (saving_day * 30) if saving_day>0 else 0
    st.success(f"Total Bijli: {energy:.0f} Unit / Din | {energy*30:.0f} Unit / Mahina")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("Ghar Chalenge", f"{homes} Ghar")
    with c2: st.metric("Bachat / Din", f"Rs {saving_day}")
    with c3: st.metric("Bachat / Saal", f"Rs {saving_year:,}")
    with c4: st.metric("Paisa Vasool Hoga", f"{months:.1f} Mahine Me")
    st.write("---")
    st.subheader("Mahine Ka Hisab - Chart")
    df = pd.DataFrame({"Mahina": ["Jan","Feb","Mar","Apr","May","Jun"], "Bijli (Unit)": [energy*30]*6, "Bachat (Rs)": [saving_day*30]*6})
    st.bar_chart(df.set_index("Mahina"))

elif menu == "⚙️ Kaise Kaam Karta Hai":
    st.title("⚙️ Kaise Kaam Karta Hai? - Full Technology")
    st.write("---")
    st.subheader("Step 1: Dabav (Pressure)")
    st.write("Jab gadi road pe chalti hai to road 2-3 mm dabta hai. Ye dabav hi hamari energy hai.")
    st.subheader("Step 2: Piezo Sensor")
    st.write("Road ke neeche PZT Crystal laga hota hai. Dabne se wo voltage banata hai. 1 sensor = 5-10 Volt")
    st.subheader("Step 3: Rectifier + Battery")
    st.write("Saare sensors ki chhoti-chhoti bijli ek jagah jama hoti hai, DC me badal ke Lithium Battery me store hoti hai.")
    st.subheader("Step 4: Use - Raat Ko")
    st.write("Raat ko wahi battery Street Light, Traffic Signal, CCTV aur EV Charging chalati hai. Din me charge, raat me use.")
    st.write("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Kya-Kya Lagega?")
        st.write("• Piezoelectric Sensors - 5000 / KM")
        st.write("• Copper Wiring + Rectifier")
        st.write("• Lithium Battery - 100 kWh")
        st.write("• Smart Controller + App")
        st.write("• LED Street Lights")
    with col2:
        st.subheader("Kitna Chalega?")
        st.write("• Life: 10+ Saal")
        st.write("• Maintenance: Saal me 1 baar")
        st.write("• Waterproof: Baarish me bhi chalega")
        st.write("• Load: Truck bhi chal sakta hai")
        st.write("• Warranty: 5 Saal")
    st.success("Technology: Piezoelectric Effect - Duniya bhar me Israel, Japan, UK me use ho rahi hai.")

elif menu == "💰 Cost aur Fayda":
    st.title("💰 Cost aur Fayda - Pura Hisab")
    st.write("---")
    km = st.slider("Kitne KM Ke Liye Hisab Dekhna Hai?", 1, 20, 1)
    total_cost = km * 700000
    total_energy = km * 1200 * 365
    total_saving = total_energy * 8
    st.subheader(f"{km} KM Ke Liye")
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Total Kharcha (1 Baar)", f"Rs {total_cost:,}")
    with c2: st.metric("Bijli / Saal", f"{total_energy:,} Unit")
    with c3: st.metric("Bachat / Saal", f"Rs {total_saving:,}")
    st.write("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Kharcha - Kahan Lagega? (1 KM)")
        st.write("Piezo Sensors: Rs 4,50,000 (64%)")
        st.write("Battery + Inverter: Rs 1,50,000 (21%)")
        st.write("Labour + Installation: Rs 1,00,000 (15%)")
        st.write("**Total: Rs 7,00,000**")
    with col2:
        st.subheader("Fayda - Har Saal")
        st.write("Bijli: 4,38,000 Unit")
        st.write("Paise: Rs 35,00,000 Bachat")
        st.write("CO2 Kam: 350 Ton / Saal")
        st.write("Street Light: 600 Light FREE")
    st.success(f"{km} KM me kharcha {total_cost/ (total_saving/12):.1f} mahine me vasool ho jayega, uske baad 10 saal tak FREE bijli!")

elif menu == "🛒 Price & Order":
    st.title("🛒 Price & Order - Abhi Book Karo")
    st.write("Apna package chuno, form bharo, hum call karenge.")
    st.write("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("1. DEMO PACK")
        st.write("**100 Meter Road**")
        st.write("School / Exhibition / Demo Ke Liye")
        st.write("Bijli: 120 Unit / Din")
        st.write("10 Ghar / 50 Light")
        st.write("**Price: Rs 75,000**")
        st.write("Delivery: 15 Din")
    with c2:
        st.subheader("2. SOCIETY PACK ⭐ BEST")
        st.write("**1 KM Road**")
        st.write("Builder / Society Ke Liye")
        st.write("Bijli: 1200 Unit / Din")
        st.write("150 Ghar + Full Society Light FREE")
        st.write("**Price: Rs 7,00,000**")
        st.write("Delivery: 30 Din")
    with c3:
        st.subheader("3. CITY PACK")
        st.write("**10 KM Road**")
        st.write("Nagar Nigam / Smart City Ke Liye")
        st.write("Bijli: 12,000 Unit / Din")
        st.write("1500 Ghar + 6000 Light FREE")
        st.write("**Price: Baat Karke Fix Hoga**")
        st.write("Delivery: 90 Din")
    st.write("---")
    st.subheader("📝 Order Form - Abhi Bhejo")
    name = st.text_input("Tumhara / Company Ka Naam *")
    phone = st.text_input("Mobile Number *")
    city = st.text_input("City / Area", value="Indore")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam / Sarkar", "Builder / Society", "School / College", "Aur Koi"])
    pack = st.selectbox("Kaunsa Pack Chahiye?", ["Demo Pack - Rs 75,000", "Society Pack - Rs 7,00,000 - BEST", "City Pack - Baat Karni Hai"])
    km = st.number_input("Kitne KM Pe Lagana Hai?", min_value=1, value=1)
    msg = st.text_area("Aur Kuch Batana Ho To")
    if st.button("✅ ORDER BHEJO"):
        if name == "" or phone == "":
            st.warning("Naam aur Number to likh do!")
        else:
            st.success(f"Thanks {name}! Tumhara {pack} ka order mil gaya. Hum {phone} pe 24 ghante me call karenge. {km} KM ke liye team {city} aayegi.")
            st.balloons()

elif menu == "❓ FAQ":
    st.title("❓ Sabse Zyada Puche Jane Wale Sawal")
    st.write("---")
    st.subheader("Q: Kya Baarish Me Kharab Hoga?")
    st.write("A: Nahi, saare sensor waterproof hai, road ke neeche sealed hai.")
    st.subheader("Q: Kya Gadi Ko Nuksan Hoga?")
    st.write("A: Bilkul nahi, road sirf 2mm dabta hai, gadi ko pata bhi nahi chalega.")
    st.subheader("Q: Kitne Din Me Lag Jayega?")
    st.write("A: Demo - 15 din, Society - 30 din, City - 90 din.")
    st.subheader("Q: Warranty Kitni Hai?")
    st.write("A: 5 Saal ki full warranty, 10 saal ki life.")
    st.subheader("Q: Kya Sarkar Se Permission Chahiye?")
    st.write("A: Haan, Nagar Nigam se permission hum dilwa denge, uska kaam hamara hai.")
    st.subheader("Q: Paisa Kab Vasool Hoga?")
    st.write("A: 3 Mahine me. Uske baad 10 saal tak free bijli.")

elif menu == "📞 Contact":
    st.title("📞 Contact / Feedback")
    st.write("Project ke baare me baat karni ho to yahan likho.")
    name = st.text_input("Tumhara Naam")
    area = st.text_input("Tumhara Area / Company / School")
    msg = st.text_area("Kya Bolna Chahte Ho? Kahan Lagana Chahiye?")
    if st.button("Bhej Do"):
        if name == "":
            st.warning("Naam to likh do!")
        else:
            st.success(f"Thanks {name}! Tumhara message mil gaya. Hum {area} me project lagane pe sochenge.")
    st.write("---")
    st.write("**Project By:** Divya Chouhan, Indore")
    st.write("**City:** Indore, Madhya Pradesh")
    st.write("**Mission:** Har Sadak Se Bijli Banani Hai")
