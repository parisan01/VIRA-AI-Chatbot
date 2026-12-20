import streamlit as st
from core.llm import get_response


def show_dictionary():

    st.title("📖 واژه‌نامه هوشمند")
    st.caption("معنی، ترجمه و بررسی کلمات با کمک هوش مصنوعی VIRA")

    st.write(
        "کلمه یا عبارت موردنظرت را وارد کن "
        "تا VIRA آن را برایت بررسی کند."
    )

    with st.form("dictionary_form"):
        word = st.text_input(
            "کلمه یا عبارت",
            placeholder="مثلاً: Artificial Intelligence"
        )

        submitted = st.form_submit_button(
            "🔍 جستجوی واژه",
            use_container_width=True
        )

    if submitted:

        if not word.strip():
            st.warning("لطفاً ابتدا یک کلمه وارد کن.")

        else:

            instruction = """
تو یک واژه‌نامه هوشمند و دقیق هستی.
وظیفه تو بررسی کلمه یا عبارت ورودی کاربر است.

زبان ورودی را تشخیص بده و پاسخ را به زبان فارسی ارائه کن.

پاسخ را با این ساختار بنویس:

📌 واژه:
معنی فارسی:

🌐 ترجمه:

📝 توضیح ساده:

🔹 مترادف‌ها:

🔸 متضادها:

💬 مثال در جمله:
ترجمه مثال:

🔊 تلفظ تقریبی:

اگر کلمه چند معنی دارد، معنی‌های رایج آن را توضیح بده.
اگر کلمه اشتباه نوشته شده، شکل صحیح آن را پیشنهاد بده.
از ارائه اطلاعات ساختگی خودداری کن.
پاسخ را روان، مرتب و قابل فهم بنویس.
"""

            with st.spinner("VIRA در حال بررسی واژه است..."):

                try:
                    messages = [
                        {
                            "role": "user",
                            "content": f"واژه موردنظر: {word}"
                        }
                    ]

                    response = get_response(
                        messages,
                        instruction=instruction
                    )

                    st.divider()
                    st.subheader("📚 نتیجه جستجو")

                    st.markdown(response)

                except Exception as e:
                    st.error("در دریافت پاسخ مشکلی پیش آمد.")
                    st.caption(str(e))