import streamlit as st

st.set_page_config(page_title="Road Se Bijli", page_icon="⚡")
st.title("Road Se Bijli - Gadi Se Light")

st.write("Gadi chalegi to light jalegi!")

speed = st.slider("Gadi ki speed (km/h)", 0, 120, 40)
cars = st.number_input("1 ghante me kitni gadiyan gayi?", min_value=0, value=50)

if st.button("Bijli Banao"):
    total_energy = speed * cars * 0.05
    st.success(f"Total Bijli Bani: {total_energy:.1f} units")

    if total_energy > 100:
        st.write("Wah! Pure mohalle ki light jal jayegi!")
    elif total_energy > 20:
        st.write("Achi bijli bani hai! 2-3 ghar chal jayenge.")
    else:
        st.write("Abhi light ke liye aur gadi chahiye")
