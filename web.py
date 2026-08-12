import streamlit as st
from pathlib import Path

# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="Haroon Leather Shoes",
    page_icon="👞",
    layout="wide"
)

# =========================================================
# BLACK BACKGROUND + GOLD FONT
# =========================================================

st.markdown("""
<style>
.stApp {
    background-color: #000000;
}

h1, h2, h3, h4, h5, h6 {
    color: #D4AF37 !important;
}

p, div, span, label {
    color: #D4AF37 !important;
}

.stCaption {
    color: #D4AF37 !important;
}

hr {
    border-color: #D4AF37 !important;
}

button {
    border-color: #D4AF37 !important;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# IMAGE PATHS
# =========================================================

BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR / "images"

shoe_image = IMAGE_DIR / "shoe1.jpeg"
wallet_image = IMAGE_DIR / "wallet.jpeg"

# =========================================================
# TITLE
# =========================================================

st.title("HAROON LEATHER SHOES")

st.caption("Premium Formal Leather Footwear • Mumbai")

st.divider()

# =========================================================
# INTRO
# =========================================================

st.header("Step Into Elegance")

st.write(
    "Premium formal leather shoes and classic leather accessories."
)

st.divider()

# =========================================================
# PRODUCTS
# =========================================================

st.header("Our Collection")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Formal Leather Shoes")

    if shoe_image.exists():
        st.image(
            str(shoe_image),
            caption="Premium Formal Leather Shoes",
            use_container_width=True
        )
    else:
        st.warning("shoe1.jpeg not found.")

    st.write(
        "Elegant leather formal shoes suitable for "
        "business, weddings and special occasions."
    )

with col2:

    st.subheader("Premium Leather Wallet")

    if wallet_image.exists():
        st.image(
            str(wallet_image),
            caption="Premium Leather Wallet",
            use_container_width=True
        )
    else:
        st.warning("wallet.jpeg not found.")

    st.write(
        "Classic leather wallet with a premium finish."
    )

st.divider()

# =========================================================
# STORE
# =========================================================

st.header("Visit Our Store")

st.write(
    "Saifee Building\n\n"
    "Shop No. 3\n\n"
    "37 Sanki Street\n\n"
    "Byculla (W), Mumbai - 400008"
)

st.divider()

# =========================================================
# CONTACT
# =========================================================

st.header("Contact Us")

st.write("📞 +91 99300 25974")

st.link_button(
    "WhatsApp Us",
    "https://wa.me/919930025974"
)

st.divider()

# =========================================================
# FOOTER
# =========================================================

st.header("HAROON LEATHER SHOES")

st.caption(
    "Premium Formal Leather Footwear • Mumbai"
)

st.caption(
    "© 2026 Haroon Leather Shoes. All Rights Reserved."
)
.
