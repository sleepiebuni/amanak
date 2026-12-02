import streamlit as st
from amanak import AmanakSystem

st.set_page_config(
    page_title="AMANAK | أمانك",
    page_icon="logo.jpg",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #101929;
    color: #ffffff;
}
.block-container {
    max-width: 750px;
    direction: rtl;
    padding-top: 2rem;
}
h1, h2, h3, p, label {
    color: #ffffff !important;
}
[data-testid="stHeader"] {
    background: transparent;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #172c3e;
    border-radius: 22px;
}
.stButton button, .stFormSubmitButton button {
    background: #13877f;
    color: white;
    border: none;
    border-radius: 16px;
    min-height: 55px;
    font-weight: bold;
}
[data-testid="stAlert"],
[data-testid="stAlert"] [data-baseweb="notification"] {
    background: #13877f !important;
    border-radius: 16px !important;
    color: white !important;
}
[data-testid="stAlert"] * {
    color: white !important;
}
[data-testid="stAlert"],
[data-testid="stAlertContainer"],
[data-testid="stAlert"] [data-baseweb="notification"] {
    background-color: #13877f !important;
    border-radius: 16px !important;
    color: white !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlertContainer"] * {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center">
<h1 style="font-size:48px">AMANAK</h1>
<h2 style="color:#45d5c3 !important">
منظومة أمانك الذكية
</h2>
</div>
""", unsafe_allow_html=True)

st.caption("نسخة تجريبية - محاكاة وإدخال يدوي")

if "score" not in st.session_state:
    st.session_state.score = None
    st.session_state.alerts = []
    st.session_state.risk = ""

home, reports, alerts, settings = st.tabs([
    "الرئيسية",
    "التقارير",
    "التنبيهات",
    "الإعدادات"
])

with home:
    with st.container(border=True):
        st.subheader("🛡 حالة السلامة العامة")
        if st.session_state.score is None:
            message = "بانتظار تحليل البيانات"
        elif st.session_state.score == 0:
            message = "🟢 الوضع آمن حسب المحاكاة"
        else:
            message = st.session_state.risk

        st.markdown(f'<div style="background:#13877f;color:white;padding:18px;border-radius:16px;text-align:center;font-weight:bold;">{message}</div>', unsafe_allow_html=True)

    with st.form("devices"):
        c1, c2 = st.columns(2)

        with c1:
            with st.container(border=True):
                st.subheader("⌚ الساعة الذكية")
                oxygen = st.slider("الأكسجين", 0, 100, 96)
                gas = st.checkbox("غازات ضارة")

            with st.container(border=True):
                st.subheader("🧤 القفاز الذكي")
                injury = st.checkbox("مؤشرات إصابة")

        with c2:
            with st.container(border=True):
                st.subheader("🚘 الكرسي الذكي")
                accident = st.checkbox("حادث مروري")
                response = st.checkbox("السائق مستجيب", value=True)

            with st.container(border=True):
                st.subheader("🛣 الطرق الذكية")
                road = st.checkbox("حادث على الطريق")

        submitted = st.form_submit_button(
            "تحليل مؤشرات السلامة",
            use_container_width=True
        )

    if submitted:
        a = AmanakSystem()
        a.smart_watch(oxygen, gas)
        a.smart_car_seat(accident, response)
        a.smart_glove(injury)
        a.smart_road(road)

        st.session_state.score = min(100, max(0, a.risk_score))
        st.session_state.risk = a.calculate_risk()
        st.session_state.alerts = list(a.alerts)
        st.rerun()

    if st.session_state.score is not None:
        st.metric("درجة الخطورة التجريبية", st.session_state.score)
        st.progress(int(st.session_state.score))

with reports:
    st.subheader("📊 تقارير السلامة")
    if st.session_state.score is None:
        st.info("لم يتم إجراء تحليل بعد")
    else:
        st.metric("درجة الخطورة", st.session_state.score)
        st.metric("عدد التنبيهات", len(st.session_state.alerts))
        st.write(st.session_state.risk)

def turquoise_box(message):
    st.markdown(
        f'<div style="background-color:#13877f;color:white;padding:18px;border-radius:16px;text-align:center;font-weight:bold;">{message}</div>',
        unsafe_allow_html=True
    )

with alerts:
    st.subheader("🔔 مركز التنبيهات")
    if st.session_state.score is None:
        turquoise_box("بانتظار إجراء التحليل")
    elif st.session_state.alerts:
        for alert in st.session_state.alerts:
            turquoise_box(alert)
    else:
        turquoise_box("لا توجد تنبيهات في المحاكاة")

with settings:
    st.subheader("⚙️ حول التطبيق")
    st.image("logo.jpg", width=100)
    st.write("AMANAK | أمانك")
    st.write("الإصدار التجريبي 1.0")
    st.write("منظومة ذكية للكشف المبكر عن المخاطر")
    turquoise_box("وضع التشغيل: المحاكاة والإدخال اليدوي")

st.divider()
st.caption("مشروع تخرج | AMANAK")
st.caption("نموذج تجريبي وليس جهاز كشف معتمداً أو بديلاً عن خدمات الطوارئ.")
