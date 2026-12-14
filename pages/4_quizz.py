import base64
import streamlit as st
from pathlib import Path
import time

def get_base64_image(image_path: Path) -> str:
    path = Path(image_path)
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def apply_css(css_path: Path, bg_b64: str) -> None:
    css = css_path.read_text(encoding="utf-8")
    css = css.replace("{{BG_B64}}", bg_b64)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

BASE_DIR = Path(__file__).parent.parent

bg_base64 = get_base64_image(BASE_DIR / "images" / "background.svg")
apply_css(BASE_DIR / "style.css", bg_base64)


questions = {
    "love": [
        "сильно",
        "дуже сильно",
        "дуже-дуже сильно"
    ],

    "best present for me": [
        "Ти",
        "Марія Моргун",
        "ти"
    ],

    "ready": [
        "Так",
        "звісно",
        "??"
    ],

    "best friend": [
        "Я",
        "Звісно, я",
        "Навіть не сумнівайся"
    ],

    "how amazing am I": [
        "Неймовірно",
        "Просто вау",
        "Немає слів"
    ],

    "will you always be my friend": [
        "Так",
        "Обіцяю",
        "А є інші варіанти?"
    ],

    "who is the birthday queen": [
        "Я",
        "Ти",
        "Ми обидві"
    ],

    "how much fun are we going to have": [
        "Багато",
        "Дуже багато",
        "Більше, ніж дозволяє закон"
    ],

    "what do you deserve today": [
        "Найкращий подарунок",
        "Море обіймів",
        "Усе на світі"
    ],

    "are you the best person ever": [
        "Так",
        "Безперечно",
        "Це навіть не обговорюється"
    ],

    "one more question": [
        "Я готова!",
        "ДАААА",
        "ДЕ МІЙ ПОДАРУНОК?"
    ]
}

if "show_quizz" not in st.session_state:
    st.session_state.show_quizz = True

if "submitted" not in st.session_state:
    st.session_state.submitted = False

def hide_button():
    st.session_state.show_quizz = False

if st.session_state.show_quizz:
    with st.container(key="cat"):
        st.image(BASE_DIR / "images" / "cat.png", width=600)

    st.button("Click here!", key="button", on_click=hide_button)

elif st.session_state.submitted:
    progress_bar = st.progress(0)
    percentage = st.empty()

    cat_b64 = get_base64_image(BASE_DIR / "images" / "load_img.jpg")  

    st.markdown(
        f"""
        <div class="load-img-box">
            <img src="data:image/png;base64,{cat_b64}" alt="Loading image">
        </div>
        """,
        unsafe_allow_html=True,
    )

    for i in range(101):
        progress_bar.progress(i)
        percentage.markdown(
            f'<div class="loading-percent">{i}%</div>',
            unsafe_allow_html=True
        )
        time.sleep(0.1)

    progress_bar.progress(100)
    time.sleep(0.2)
    st.switch_page("pages/5_gallery_page.py")
    
else:
    quiz_placeholder = st.empty()

    with quiz_placeholder.container():
        with st.container(key="quizz_cat"):
            st.image(BASE_DIR / "images" / "cat.svg", width=400)

        with st.form("quizz_form"):
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown("<div class='q-title'>Як сильно я тебе люблю?</div>", unsafe_allow_html=True)
                love = st.radio("Як сильно я тебе люблю?", questions["love"], label_visibility="collapsed")
                st.divider()
                st.markdown("<div class='q-title'>Найкращий подарунок для мене?</div>", unsafe_allow_html=True)
                present = st.radio("Найкращий подарунок для мене?", questions["best present for me"], label_visibility="collapsed")
            with col2:
                st.markdown("<div class='q-title'>Готова отримати подарунок?</div>", unsafe_allow_html=True)
                ready = st.radio("Готова отримати подарунок?", questions["ready"], label_visibility="collapsed")
                st.divider()
                st.markdown("<div class='q-title'>Хто найкраща подруга у світі?</div>", unsafe_allow_html=True)
                friend = st.radio("Хто найкраща подруга у світі?", questions["best friend"], label_visibility="collapsed")

            with col3:
                st.markdown("<div class='q-title'>Наскільки я неймовірна?</div>", unsafe_allow_html=True)
                amazing = st.radio("Наскільки я неймовірна?", questions["how amazing am I"], label_visibility="collapsed")
                st.divider()
                st.markdown("<div class='q-title'>Ти завжди будеш моєю подругою?</div>", unsafe_allow_html=True)
                always_friend = st.radio("Ти завжди будеш моєю подругою?", questions["will you always be my friend"], label_visibility="collapsed")
                
            with col4:
                st.markdown("<div class='q-title'>Хто є королевою дня народження?</div>", unsafe_allow_html=True)
                birthday_queen = st.radio("Хто є королевою дня народження?", questions["who is the birthday queen"], label_visibility="collapsed")
                st.divider()
                st.markdown("<div class='q-title'>Наскільки весело ми зможемо провести час?</div>", unsafe_allow_html=True)
                fun = st.radio("Наскільки весело ми зможемо провести час?", questions["how much fun are we going to have"], label_visibility="collapsed")
            
            submitted = st.form_submit_button("Submit", key="submit_button")

            if submitted:
                st.session_state.submitted = True
                quiz_placeholder.empty()  # Миттєво прибираємо форму і кота
                st.rerun()