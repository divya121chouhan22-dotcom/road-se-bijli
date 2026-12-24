import streamlit as st

st.set_page_config(page_title="Road Se Bijli - Indore", page_icon="⚡", layout="wide")

menu = st.sidebar.radio("Menu", ["Home", "Live Calculator", "Kaise Kaam Karta Hai", "Cost aur Fayda", "Price & Order", "Contact"])
st.sidebar.write("---")
st.sidebar.write("Project: Road Se Bijli")
st.sidebar.write("City: Indore, MP")
st.sidebar.write("For: Nagar Nigam & Builders")

if menu == "Home":
    st.title("Road Se Bijli")
    st.subheader("Gadi Chalegi, To Light Jalegi - Indore Ke Liye Real Solution")
    st.write("---")
    st.write("Indore me har din lakhon gadiya sadko pe chalti hai. Unki energy abhi waste ho jati hai. Hamara project usi waste energy ko bijli me badalta hai.")
    st.write("")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("1 KM Road Se", "1200 Unit / Din")
    with col2:
        st.metric("Gadiya / Din (AB Road)", "85,000+")
    with col3:
        st.metric("Ghar Chal Sakte Hai", "150+ Ghar")
    st.write("---")
    st.subheader("Kiske Liye Hai Ye?")
    st.write("1. Nagar Nigam - Street Light ka bill bachane ke liye")
    st.write("2. Builder / Society - Society ki light free karne ke liye")
    st.write("3. School / College - Demo Model ke liye")
    st.success("3 Mahine Me Paisa Vasool - Uske Baad Pure Fayda!")

elif menu == "Live Calculator":
    st.title("Live Calculator - Real Data")
    st.write("Apni sadak ka data daalo, dekho kitni bijli banegi.")
    st.write("---")
    road = st.selectbox("Sadak Chuno", ["AB Road, Indore", "MG Road, Indore", "Ring Road, Indore", "Apni Sadak"])
    if road == "AB Road, Indore":
        default_cars = 85000
    elif road == "MG Road, Indore":
        default_cars = 60000
    elif road == "Ring Road, Indore":
        default_cars = 70000
    else:
        default_cars = 20000
    cars = st.number_input("1 Din Me Kitni Gadiya?", value=default_cars)
    avg_weight = st.slider("Gadi Ka Average Weight (kg)", 100, 5000, 1200)
    length = st.slider("Road Ki Lambai (KM)", 1, 10, 1)
    energy = cars * avg_weight * 0.00002 * length
    homes = int(energy / 8)
    saving = int(energy * 8)
    st.success(f"Total Bijli: {energy:.0f} Unit / Din")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Ghar Chalenge", f"{homes} Ghar")
    with col2:
        st.metric("Paise Bachenge", f"Rs {saving} / Din")
    with col3:
        st.metric("Street Light", f"{int(energy/2)} Light")

elif menu == "Kaise Kaam Karta Hai":
    st.title("Kaise Kaam Karta Hai?")
    st.write("---")
    st.subheader("Step 1: Dabav")
    st.write("Gadi road pe chalti hai, road 2-3 mm dabta hai.")
    st.subheader("Step 2: Piezo Sensor")
    st.write("Road ke neeche Piezoelectric crystal laga hota hai. Dabne se wo voltage banata hai.")
    st.subheader("Step 3: Store")
    st.write("Ye chhoti-chhoti bijli rectifier se hokar battery me store hoti hai.")
    st.subheader("Step 4: Use")
    st.write("Raat ko wahi battery street light, signal aur charging point chalati hai.")
    st.write("---")
    st.write("Technology: Piezoelectric Effect")
    st.write("Material: PZT Crystal + Asphalt Road")
    st.write("Life: 10+ Saal")

elif menu == "Cost aur Fayda":
    st.title("Cost aur Fayda - 1 KM Ke Liye")
    st.write("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Kharcha (One Time)")
        st.write("Piezo Sensors: Rs 4,50,000")
        st.write("Wiring + Battery: Rs 1,50,000")
        st.write("Installation: Rs 1,00,000")
        st.write("Total: Rs 7,00,000")
    with col2:
        st.subheader("Fayda (Har Saal)")
        st.write("Bijli Banegi: 4,38,000 Unit / Saal")
        st.write("Paise Bachenge: Rs 35,00,000 / Saal")
        st.write("Kharcha 3 Mahine Me Vasool")
        st.write("Pollution: Zero")
    st.success("Isliye ye project Indore Nagar Nigam ke liye perfect hai.")

elif menu == "Price & Order":
    st.title("Price & Order - Abhi Book Karo")
    st.write("Apne liye sahi package chuno, order karo.")
    st.write("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Demo Pack")
        st.write("100 Meter Road")
        st.write("School / Exhibition Ke Liye")
        st.write("Price: Rs 75,000")
        st.write("Bijli: 120 Unit / Din")
    with col2:
        st.subheader("Society Pack - Builder Ke Liye")
        st.write("1 KM Road")
        st.write("1 Society / Mohalla Ke Liye")
        st.write("Price: Rs 7,00,000")
        st.write("Bijli: 1200 Unit / Din")
        st.write("150 Ghar + Street Light Free")
    with col3:
        st.subheader("City Pack - Nagar Nigam Ke Liye")
        st.write("10 KM Road")
        st.write("Pure Area Ke Liye")
        st.write("Price: Baat Karke Fix Hoga")
        st.write("Bijli: 12,000 Unit / Din")
    st.write("---")
    st.subheader("Order Form")
    name = st.text_input("Tumhara / Company Ka Naam")
    phone = st.text_input("Mobile Number")
    typ = st.selectbox("Tum Kaun Ho?", ["Nagar Nigam", "Builder / Society", "School / College", "Aur Koi"])
    pack = st.selectbox("Kaunsa Pack Chahiye?", ["Demo Pack - Rs 75,000", "Society Pack - Rs 7,00,000", "City Pack - Baat Karni Hai"])
    km = st.number_input("Kitne KM Road Pe Lagana Hai?", min_value=1, value=1)
    if st.button("Order Bhejo"):
        if name == "" or phone == "":
            st.warning("Naam aur Number to likh do!")
        else:
            st.success(f"Thanks {name}! Tumhara {pack} ka order mil gaya. Hum {phone} pe call karke baat karenge. {km} KM ke liye team aayegi.")

elif menu == "Contact":
    st.title("Contact / Feedback")
    st.write("Apna feedback do, hum aapse contact karenge.")
    name = st.text_input("Tumhara Naam")
    area = st.text_input("Tumhara Area / School / College")
    msg = st.text_area("Tumhe Ye Project Kaisa Laga? Kahan Lagana Chahiye?")
    if st.button("Bhej Do"):
        if name == "":
            st.warning("Naam to likh do!")
        else:
            st.success(f"Thanks {name}! Tumhara feedback mil gaya. Hum {area} me ye project lagane pe sochenge.")
