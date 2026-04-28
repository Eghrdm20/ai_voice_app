import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="AI Voice App", page_icon="🎙️")

st.title("🎙️ تطبيق تحويل النص إلى صوت")
st.write("اكتب أي نص، وسيتم تحويله إلى صوت باستخدام الذكاء الاصطناعي.")

text = st.text_area(
    "النص",
    value="مرحبًا! هذا مثال لصوت مولّد بالذكاء الاصطناعي.",
    height=160
)

voice = st.selectbox(
    "اختر الصوت",
    ["marin", "cedar", "alloy", "nova", "coral", "echo", "fable", "onyx", "sage", "shimmer"]
)

style = st.text_input(
    "طريقة الكلام",
    value="تحدث بأسلوب واضح، ودود، ومتحمس قليلًا."
)

if st.button("توليد الصوت"):
    if not OPENAI_API_KEY:
        st.error("لم يتم العثور على OPENAI_API_KEY داخل ملف .env")
    elif not text.strip():
        st.warning("اكتب نصًا أولًا.")
    else:
        with st.spinner("جاري توليد الصوت..."):
            url = "https://api.openai.com/v1/audio/speech"

            headers = {
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": "gpt-4o-mini-tts",
                "voice": voice,
                "input": text,
                "instructions": style,
                "response_format": "mp3"
            }

            response = requests.post(url, headers=headers, json=payload)

            if response.status_code == 200:
                audio_file = "output.mp3"

                with open(audio_file, "wb") as f:
                    f.write(response.content)

                st.success("تم توليد الصوت بنجاح!")
                st.audio(audio_file, format="audio/mp3")

                with open(audio_file, "rb") as f:
                    st.download_button(
                        label="تحميل الصوت",
                        data=f,
                        file_name="ai_voice.mp3",
                        mime="audio/mpeg"
                    )
            else:
                st.error("حدث خطأ أثناء توليد الصوت.")
                st.code(response.text)
