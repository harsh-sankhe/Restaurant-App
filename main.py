import streamlit as st
from langchain_helper import generate_restaurant_name_and_items

st.set_page_config(page_title="AI Restaurant Generator", page_icon="🍽️", layout="centered")

st.title("🍽️ AI Restaurant & Menu Generator")
st.markdown("Type any cuisine below to generate a unique restaurant concept and signature menu!")

st.sidebar.header("🍳 Choose Your Cuisine")
cuisine = st.sidebar.text_input(
    "Type a cuisine (e.g., Indian, Italian, Japanese):",
    placeholder="Enter cuisine here..."
)

st.sidebar.caption("Or pick a popular one:")
quick_cuisines = ["🇮🇳 Indian", "🇮🇹 Italian", "🇲🇽 Mexican", "🇯🇵 Japanese", "🇱🇧 Lebanese"]
for item in quick_cuisines:
    if st.sidebar.button(item, use_container_width=True):
        cuisine = item.split(" ", 1)[1]

if cuisine:
    with st.spinner(f"👨‍🍳 Cooking up a {cuisine} restaurant concept..."):
        response = generate_restaurant_name_and_items(cuisine)

    restaurant_name = response["restaurant_name"].strip().strip('"')
    menu_items = response["menu_items"].strip().split(",")

    st.divider()
    st.subheader(f"✨ {restaurant_name}")
    st.caption(f"Authentic {cuisine} Dining Experience")

    st.markdown("### 📜 Signature Menu")
    for item in menu_items:
        clean_item = item.strip()
        if clean_item:
            st.markdown(f"* {clean_item}")
else:
    st.info("👈 Type a cuisine in the sidebar (or click a preset button) to get started!")
