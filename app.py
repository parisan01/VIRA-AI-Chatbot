import streamlit as st

st.set_page_config(
    page_title="VIRA",
    page_icon="💙",
    layout="wide"
)

from components.sidebar import show_sidebar
from components.interface import show_interface
from components.features import show_features
from components.dictionary import show_dictionary
from components.settings import show_settings
from components.about import show_about


# مقداردهی اولیه اطلاعات برنامه
if "page" not in st.session_state:
    st.session_state.page = "chat"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_conversation_id" not in st.session_state:
    st.session_state.current_conversation_id = None


# نمایش منوی کناری
show_sidebar()


# مدیریت صفحات VIRA
if st.session_state.page == "chat":

    show_interface()

elif st.session_state.page in [
    "learning",
    "translation",
    "summary",
    "quiz"
]:

    show_features()

elif st.session_state.page == "dictionary":

    show_dictionary()

elif st.session_state.page == "settings":

    show_settings()

elif st.session_state.page == "about":

    show_about()

elif st.session_state.page == "history":

    st.title("🕘 تاریخچه گفتگوها")
    st.info("✨ این قابلیت به‌زودی به VIRA اضافه می‌شود.")

elif st.session_state.page == "notebook":

    st.title("📝 دفترچه یادداشت")
    st.info("✨ این قابلیت به‌زودی به VIRA اضافه می‌شود.")

else:

    st.warning("صفحه موردنظر پیدا نشد.")