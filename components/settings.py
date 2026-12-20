import streamlit as st


def show_settings():

    # مقادیر پیش‌فرض
    if "vira_theme" not in st.session_state:
        st.session_state.vira_theme = "روشن"

    if "vira_font_size" not in st.session_state:
        st.session_state.vira_font_size = 16

    st.title("⚙️ تنظیمات VIRA")

    st.write(
        "در این قسمت می‌توانید ظاهر و تنظیمات "
        "محیط ویرا را مطابق سلیقه خود تغییر دهید."
    )

    st.divider()

    # -------------------------
    # تغییر تم
    # -------------------------

    st.subheader("🎨 ظاهر برنامه")

    theme = st.selectbox(
        "انتخاب تم برنامه",
        ["روشن", "تاریک"],
        index=["روشن", "تاریک"].index(
            st.session_state.vira_theme
        )
    )

    st.session_state.vira_theme = theme

    # -------------------------
    # تنظیم اندازه فونت
    # -------------------------

    st.divider()

    st.subheader("🔤 اندازه نوشته‌ها")

    font_size = st.slider(
        "اندازه فونت",
        min_value=12,
        max_value=24,
        value=st.session_state.vira_font_size,
        step=1
    )

    st.session_state.vira_font_size = font_size

    st.markdown(
        f"""
        <style>
        .stApp {{
            font-size: {font_size}px;
        }}

        .stApp p,
        .stApp label,
        .stApp li {{
            font-size: {font_size}px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

    # -------------------------
    # اعمال تم
    # -------------------------

    if theme == "تاریک":

        st.markdown(
            """
            <style>
            .stApp {
                background-color: #111827;
                color: #F9FAFB;
            }

            [data-testid="stSidebar"] {
                background-color: #1F2937;
            }

            .stApp p,
            .stApp label,
            .stApp h1,
            .stApp h2,
            .stApp h3 {
                color: #F9FAFB;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <style>
            .stApp {
                background-color: #FFFFFF;
                color: #1E293B;
            }

            [data-testid="stSidebar"] {
                background-color: #F1F5F9;
            }

            .stApp p,
            .stApp label,
            .stApp h1,
            .stApp h2,
            .stApp h3 {
                color: #1E293B;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

    st.caption("تغییرات ظاهری در نشست فعلی برنامه اعمال می‌شوند.")

    # -------------------------
    # نصب اپلیکیشن
    # -------------------------

    st.divider()

    st.subheader("📱 نصب اپلیکیشن VIRA")

    st.write(
        "با نصب VIRA می‌توانید دسترسی راحت‌تری "
        "به آن داشته باشید."
    )

    if st.button("📲 راهنمای نصب اپلیکیشن"):

        st.info(
            "برای نصب VIRA، ابتدا آن را در مرورگر باز کنید. "
            "سپس از منوی مرورگر گزینه "
            "Add to Home Screen یا Install App را انتخاب کنید، "
            "اگر این گزینه برای نسخه فعلی سایت در دسترس باشد."
        )