import streamlit as st
from core.llm import get_response


def run_ai(text, instruction):

    if not text.strip():
        st.warning("لطفاً ابتدا متن یا موضوع موردنظر را وارد کن.")
        return

    with st.spinner("ویرا در حال پردازش است..."):

        answer = get_response(
            messages=[
                {
                    "role": "user",
                    "content": text
                }
            ],
            instruction=instruction
        )

    st.markdown("### پاسخ ویرا")
    st.markdown(answer)


def show_features():

    page = st.session_state.get("page", "chat")

    # آموزش
    if page == "learning":

        st.title("🎓 یادگیری و آموزش")

        st.write(
            "موضوعی که می‌خواهی یاد بگیری را وارد کن."
        )

        topic = st.text_area(
            "موضوع آموزشی",
            placeholder="مثلاً جبرخطی چیست؟",
            height=150
        )

        level = st.selectbox(
            "سطح آموزش",
            ["مقدماتی", "متوسط", "پیشرفته"]
        )

        if st.button("شروع آموزش", use_container_width=True):

            instruction = f"""
            تو یک معلم حرفه‌ای هستی.
            موضوع را در سطح {level} آموزش بده.
            از زبان ساده و روان استفاده کن.
            آموزش باید شامل موارد زیر باشد:
            1. تعریف موضوع
            2. توضیح کامل و مرحله‌ای
            3. مثال کاربردی
            4. نکات مهم
            5. یک تمرین برای یادگیری
            """

            run_ai(topic, instruction)

    # مترجم
    elif page == "translation":

        st.title("🌐 مترجم هوشمند")

        direction = st.radio(
            "جهت ترجمه",
            [
                "فارسی به انگلیسی",
                "انگلیسی به فارسی"
            ]
        )

        text = st.text_area(
            "متن موردنظر",
            placeholder="متن خود را وارد کن...",
            height=180
        )

        if st.button("ترجمه کن", use_container_width=True):

            instruction = f"""
            تو یک مترجم حرفه‌ای هستی.
            متن را از {direction.split(' به ')[0]}
            به {direction.split(' به ')[1]} ترجمه کن.
            ترجمه باید دقیق، روان و طبیعی باشد.
            فقط ترجمه را ارائه بده.
            """

            run_ai(text, instruction)

    # خلاصه ساز
    elif page == "summary":

        st.title("📝 خلاصه‌ساز متن")

        text = st.text_area(
            "متن خود را وارد کن",
            placeholder="متن طولانی خود را اینجا قرار بده...",
            height=250
        )

        style = st.selectbox(
            "نوع خلاصه",
            [
                "خلاصه کوتاه",
                "خلاصه کامل و مفهومی",
                "نکته‌ای و بولت‌بندی شده"
            ]
        )

        if st.button("خلاصه‌سازی", use_container_width=True):

            instruction = f"""
            تو یک متخصص خلاصه‌سازی هستی.
            متن را به شکل {style} خلاصه کن.
            نکات اصلی و اطلاعات مهم را حفظ کن.
            چیزی از خودت به متن اضافه نکن.
            """

            run_ai(text, instruction)

    # آزمون ساز
    elif page == "quiz":

        st.title("📚 آزمون‌ساز هوشمند")

        text = st.text_area(
            "متن آموزشی یا درسی را وارد کن",
            placeholder="مطالبی که می‌خواهی از آن آزمون ساخته شود...",
            height=250
        )

        count = st.slider(
            "تعداد سؤالات",
            min_value=3,
            max_value=20,
            value=5
        )

        question_type = st.selectbox(
            "نوع سؤالات",
            [
                "چهارگزینه‌ای",
                "تشریحی",
                "ترکیبی"
            ]
        )

        difficulty = st.select_slider(
            "سطح دشواری",
            options=["آسان", "متوسط", "سخت"]
        )

        if st.button("ساخت آزمون", use_container_width=True):

            instruction = f"""
            تو یک طراح حرفه‌ای آزمون هستی.

            فقط بر اساس متن داده شده سؤال طراحی کن.

            تعداد سؤالات: {count}
            نوع سؤال: {question_type}
            دشواری: {difficulty}

            سؤالات را شماره‌گذاری کن.
            پاسخ‌نامهرا در انتهای آزمون
            و در بخشی جداگانه قرار بده.

            هیچ مطلبی خارج از متن وارد نکن.
            """

            run_ai(text, instruction)