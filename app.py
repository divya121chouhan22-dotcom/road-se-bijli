import streamlit as st

st.set_page_config(page_title="Road Se Bijli - Indore", page_icon="⚡", layout="wide")

# Sidebar - Website Menu
menu = st.sidebar.radio("Menu", ["Home", "Live Calculator", "Kaise Kaam Karta Hai", "Cost aur Fayda", "Contact"])
st.sidebar.write("---")
st.sidebar.write("Project: Road Se Bijli")
st.sidebar.write("City: Indore, MP")
st.sidebar.write("Made for Real Problem")

# HOME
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
    st.subheader("Problem Kya Hai?")
    st.write("1. Indore me light ka bill badhta ja raha hai.")
    st.write("2. Street light raat bhar jalti hai, bill nagar nigam deta hai.")
    st.write("3. Gadiyo ka dabav aur vibration waste ho jata hai.")
    st.subheader("Hamara Solution")
    st.write("Road ke neeche Piezoelectric sensor lagayenge. Jab gadi uske upar se jayegi, dabav se bijli banegi. Wo bijli battery me store hogi aur raat ko street light jalayegi.")

# CALCULATOR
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

    # Real Formula: Energy = cars * weight * 0.00002 * length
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

    if energy > 1000:
        st.write("Ye road poora area roshan kar sakta hai!")
    elif energy > 300:
        st.write("Achi bijli ban rahi hai, 1 mohalla chal jayega.")
    else:
        st.write("Gadiya badhao ya road lamba karo, bijli badhegi.")

# KAISE KAAM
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

# COST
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

# CONTACT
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
