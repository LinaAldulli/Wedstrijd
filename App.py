import streamlit as st

# 1. Instellingen
st.set_page_config(page_title="Wedstrijd", layout="centered")

# 2. Database
users_db = {
    "483921": "أهلاً بك<br>1- سرد الخمسة الأولى - 100 ألف<br>2- سرد الخمسة الأولى والأخيرة - 200 ألف",
    "105738": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سرد الخمسة الأخيرة - 200 ألف",
    "762504": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سرد الخمسة الأولى - 200 ألف",
    "394816": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سرد الخمسة الأخيرة - 200 ألف",
    "258971": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سرد الخمسة الأخيرة - 200 ألف",
    "670142": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سورة البقرة وآل عمران - 200 ألف",
    "839265": "أهلاً بك<br>1- سرد الخمسة الأخيرة - 100 ألف<br>2- سورة البقرة وسرد الخمسة الأخيرة - 200 ألف",
    "914573": "أهلاً بك<br>1- سرد الخمسة الأولى - 100 ألف<br>2- سرد الخمسة الأولى والأخيرة - 200 ألف",
    "326481": "أهلاً بك<br>1- سرد الخمسة الثانية - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "547209": "أهلاً بك<br>1- سرد الخمسة الأخيرة - 100 ألف<br>2- سورة البقرة وسرد الخمسة الأخيرة - 200 ألف",
    "681430": "أهلاً بك<br>1- الخمسة الثانية - 100 ألف<br>2- سرد أول عشرة - 200 ألف",
    "195872": "أهلاً بك<br>1- سرد الخمسة الأخيرة - 100 ألف<br>2- سورة البقرة وسرد الخمسة الأخيرة - 200 ألف",
    "730946": "أهلاً بك<br>1- سرد الخمسة الأولى - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "864205": "أهلاً بك<br>1- سرد الخمسة الأولى - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "219637": "أهلاً بك<br>1- سرد أول سبعة أجزاء - 100 ألف<br>2- سرد أول عشرة أجزاء - 200 ألف",
    "472580": "أهلاً بك<br>1- سرد الخمسة الثانية - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "506194": "أهلاً بك<br>1- سورة المائدة والأنعام - 100 ألف<br>2- سرد أول ٧ أجزاء - 200 ألف",
    "328957": "أهلاً بك<br>1- سورة البقرة - 100 ألف<br>2- سرد أول خمسة - 200 ألف",
    "741620": "أهلاً بك<br>1- سرد الخمسة الأخيرة - 100 ألف<br>2- سورة البقرة وسرد الخمسة الأخيرة - 200 ألف",
    "853471": "أهلاً بك<br>1- سرد الخمسة الثانية - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "290684": "أهلاً بك<br>1- من الأعراف إلى التوبة - 100 ألف<br>2- سرد الخمسة الثانية - 200 ألف",
    "617938": "أهلاً بك<br>1- سرد الخمسة الرابعة - 100 ألف<br>2- سرد العشرة الوسطى - 200 ألف",
    "985124": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "403276": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "572819": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "138465": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "294507": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "769342": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "856103": "أهلاً بك<br>1- سرد عشرة أجزاء - 100 ألف<br>2- سرد ١٥ جزء - 200 ألف",
    "431978": "أهلاً بك<br>1- سرد الخمسة الثانية - 100 ألف<br>2- سرد أول عشرة - 200 ألف",
    "620495": "أهلاً بك<br>1- سرد الخمسة الأولى - 100 ألف<br>2- سرد عشرة أجزاء - 200 ألف",
    "175839": "أهلاً بك<br>1- سرد الخمسة الأخيرة - 100 ألف<br>2- سورة البقرة وسرد الخمسة الأخيرة - 200 ألف",
    "947260": "أهلاً بك<br>1- سرد البقرة - 100 ألف<br>2- سرد الخمسة الأولى - 200 ألف",
    "382614": "أهلاً بك<br>1- سرد الأحقاف والذاريات - 100 ألف<br>2- سرد الخمسة الأخيرة - 200 ألف"
}

# 3. CSS Styling
st.markdown("""
<style>
.stApp {
    background-color: #F3E5E7;
}

/* --- KNOP NAAR RECHTS --- */
div[data-testid="stButton"] {
    display: flex !important;
    justify-content: flex-end !important; /* Alles naar rechts duwen */
    width: 100% !important;
}

div[data-testid="stButton"] > button {
    background-color: #630F19; 
    color: white;
    border: none;
    /* Iets smaller gemaakt zodat je ziet dat hij rechts staat */
    width: 40% !important; 
    min-width: 150px !important;
    font-size: 30px !important; 
    padding: 10px; 
    border-radius: 15px; 
    margin-top: 15px;

    /* Marges om hem rechts te houden */
    margin-left: auto !important;
    margin-right: 20px !important; /* Klein beetje afstand van de rand */
}

div[data-testid="stButton"] > button:hover {
    background-color: #4A0404;
}

.big-welcome {
    text-align: center;
    color: #630F19; 
    font-weight: 800; 
    font-size: 40px !important; 
    line-height: 1.4;
    font-family: 'Arial', sans-serif; 
    margin: 15px 0;
}
.medium-title {
    text-align: center;
    color: #630F19; 
    font-weight: 800; 
    font-size: 35px !important; 
    margin-top: 40px;
}
.flower-row {
    display: flex;
    justify-content: center;
    gap: 25px;
    font-size: 32px;
    margin: 15px 0;
    height: 50px; 
    align-items: center;
}
/* DANSEFFECTEN VOOR DE BLOEMEN */
.flower-row.top div:nth-child(1) { transform: rotate(-20deg) translateY(8px); }
.flower-row.top div:nth-child(2) { transform: rotate(-8deg) translateY(-5px); }
.flower-row.top div:nth-child(3) { transform: rotate(8deg) translateY(-5px); }
.flower-row.top div:nth-child(4) { transform: rotate(20deg) translateY(8px); }
.flower-row.bottom div:nth-child(1) { transform: rotate(-20deg) translateY(-8px); }
.flower-row.bottom div:nth-child(2) { transform: rotate(-8deg) translateY(5px); }
.flower-row.bottom div:nth-child(3) { transform: rotate(8deg) translateY(5px); }
.flower-row.bottom div:nth-child(4) { transform: rotate(20deg) translateY(-8px); }

input { direction: rtl; text-align: center; font-size: 30px; padding: 15px; }
.result-text { text-align: center; color: #630F19; font-size: 18px; direction: rtl; line-height: 1.6; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# 4. App Logica
if "step" not in st.session_state:
    st.session_state.step = 1
if "result_message" not in st.session_state:
    st.session_state.result_message = ""

# --- STAP 1 ---
if st.session_state.step == 1:
    st.markdown("""
<div style="padding-top: 20px;">
<div class="flower-row top">
<div>🌷</div><div>🌷</div><div>🌷</div><div>🌷</div>
</div>
<div class="big-welcome">أهلاً وسهلاً بكم<br>في مسابقتنا</div>
<div class="flower-row bottom">
<div>🌷</div><div>🌷</div><div>🌷</div><div>🌷</div>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("التالي", key="btn1"):
        st.session_state.step = 2
        st.rerun()

# --- STAP 2 ---
elif st.session_state.step == 2:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown('<div class="medium-title">أدخلي رقمك</div>', unsafe_allow_html=True)

    number = st.text_input("", label_visibility="collapsed")
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("التالي", key="btn2"):
        clean = number.strip()
        if clean in users_db:
            st.session_state.result_message = users_db[clean]
            st.session_state.step = 3
            st.rerun()
        else:
            st.error("رقم غير صالح")

# --- STAP 3 ---
elif st.session_state.step == 3:
    st.markdown("<br><br>", unsafe_allow_html=True)
    msg = st.session_state.result_message
    st.markdown(f'<div class="result-text">{msg}</div>', unsafe_allow_html=True)
    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("التالي", key="btn3"):
        st.session_state.step = 1
        st.rerun()