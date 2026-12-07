import base64
import streamlit as st
from pathlib import Path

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
img_b64 = get_base64_image(BASE_DIR / "images" / "cat.png")


if "show_quizz" not in st.session_state:
    st.session_state.show_quizz = True

if "hide_quizz" not in st.session_state:
    st.session_state.hide_quizz = False

def hide_button():
    st.session_state.show_quizz = False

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

if st.session_state.show_quizz:
    with st.container(key="cat"):
        st.image(BASE_DIR / "images" / "cat.png", width=600)
    st.button("Click here!", key="button", on_click=hide_button)
    
else:
    with st.form("quizz_form"):
        col1, col2, col3, col4 = st.columns([1,1,1,1])

        with col1:
            color = st.radio("Як сильно я тебе люблю?", questions["love"])
            st.divider()  
            movie = st.radio("Найкращий подарунок для мене?", questions["best present for me"])
        with col2:
            music = st.radio("Готова отримати подарунок?", questions["ready"])
            st.divider()
            friend = st.radio("Хто найкраща подруга у світі?", questions["best friend"])
        with col3:
            amazing = st.radio("Наскільки я неймовірна?", questions["how amazing am I"])
            st.divider()
            always_friend = st.radio("Ти завжди будеш моєю подругою?", questions["will you always be my friend"])
        with col4:
            birthday_queen = st.radio("Хто є королевою дня народження?", questions["who is the birthday queen"])
            st.divider()
            fun = st.radio("Наскільки весело ми зможемо провести час?", questions["how much fun are we going to have"])
        
        submitted = st.form_submit_button("Submit", key="submit_button", on_click=lambda: st.session_state.update({"hide_quizz": True}))

        if submitted and st.session_state.hide_quizz:
            st.success(
                "Congratulations! You have successfully passed "
                "the best-friend verification. Your birthday surprise is waiting for you! 💙"
            )