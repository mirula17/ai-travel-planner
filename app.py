import streamlit as st

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️")

def recommend_destination(budget, climate, activity):
    if budget < 10000:
        if climate == "cold":
            return "Manali"
        elif climate == "hot":
            return "Goa"
        else:
            return "Mysore"

    elif 10000 <= budget <= 30000:
        if activity == "adventure":
            return "Rishikesh"
        elif activity == "relax":
            return "Pondicherry"
        else:
            return "Jaipur"

    else:
        if climate == "cold":
            return "Switzerland"
        elif climate == "hot":
            return "Bali"
        else:
            return "Paris"


# ----------------- UI -----------------
st.title("🌍 AI Travel Planner")
st.write("Tell me what kind of trip you want, and I’ll suggest the best place!")

budget = st.number_input("Enter your budget (INR):", min_value=1000, step=500)
climate = st.selectbox("Preferred climate:", ["cold", "hot", "any"])
activity = st.selectbox("Preferred activity:", ["adventure", "relax", "explore"])

if st.button("Find My Destination"):
    destination = recommend_destination(budget, climate, activity)
    st.success(f"✨ Recommended Destination: **{destination}**")
    st.balloons()
st.markdown("---")