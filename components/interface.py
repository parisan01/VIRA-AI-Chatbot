import streamlit as st

from core.llm import get_response


def show_interface():

    # مقداردهی اولیه حافظه
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # صفحه خوشامدگویی
    if len(st.session_state.messages) == 0:

        st.title("💙 VIRA")

        st.subheader("سلام! من ویرا هستم 👋")

        st.markdown(
            "دستیار هوشمند فارسی‌زبان شما برای یادگیری، رشد و بهره‌وری"
        )

        st.divider()

        st.header("🌟 چطور می‌تونم کمکت کنم؟")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("💬 گفت‌وگوی هوشمند")
            st.write("پرسش و پاسخ درباره موضوعات مختلف.")

            st.subheader("🎓 یادگیری و آموزش")
            st.write("آموزش و توضیح مفاهیم به زبان ساده.")

            st.subheader("🌐 مترجم")
            st.write("ترجمه متن بین فارسی و انگلیسی.")

        with col2:
            st.subheader("📝 خلاصه‌ساز متن")
            st.write("خلاصه‌کردن متن‌های طولانی.")

            st.subheader("📚 آزمون‌ساز")
            st.write("ساخت سؤال از مطالب آموزشی.")

            st.subheader("📖 واژه‌نامه هوشمند")
            st.write("معنی، ترجمه، مترادف، متضاد و مثال واژه‌ها.")

        st.divider()

        st.info("✨ برای شروع، پیام خودت رو در کادر پایین بنویس.")

    # نمایش پیام‌های قبلی
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # دریافت پیام جدید
    prompt = st.chat_input("پیامت رو برای ویرا بنویس...")

    if prompt:

        user_message = {
            "role": "user",
            "content": prompt
        }

        st.session_state.messages.append(user_message)

        with st.chat_message("user"):
            st.markdown(prompt)

        # دریافت پاسخ ویرا
        with st.chat_message("assistant"):

            with st.spinner("ویرا در حال فکر کردنه..."):

                try:
                    answer = get_response(
                        st.session_state.messages
                    )

                    st.markdown(answer)

                except Exception as error:
                    st.error("در دریافت پاسخ مشکلی پیش آمد.")
                    print(error)
                    return

        # ذخیره پاسخ در حافظه موقت
        assistant_message = {
            "role": "assistant",
            "content": answer
        }

        st.session_state.messages.append(assistant_message)