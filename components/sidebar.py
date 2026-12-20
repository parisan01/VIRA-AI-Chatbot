import streamlit as st

def show_sidebar():

    with st.sidebar:

        st.markdown(
            "<h1 style='text-align:center;color:#2878F5'>VIRA</h1>",
            unsafe_allow_html=True
        )

        st.markdown("---")

        pages = {
            "💬 گفت‌وگوی جدید": "chat",
            "🎓 یادگیری و آموزش": "learning",
            "🌐 مترجم": "translation",
            "📝 خلاصه‌ساز متن": "summary",
            "📚 آزمون‌ساز": "quiz",
            "📖 واژه‌نامه هوشمند": "dictionary",
            "⭐ دفترچه یادداشت": "notebook",
            "🕘 تاریخچه گفتگوها": "history",
            "⚙️ تنظیمات": "settings",
            "ⓘ درباره VIRA": "about"
        }

        for label, page in pages.items():

            if st.button(label, use_container_width=True):

                st.session_state.page = page

                if page == "chat":
                    st.session_state.messages = []
                    st.session_state.current_conversation_id = None

                st.rerun()

        st.markdown("---")
        st.caption("VIRA AI Assistant")
        st.caption("Version 1.0")