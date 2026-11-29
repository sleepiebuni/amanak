import streamlit as st
from amanak import AmanakSystem
st.set_page_config(page_title="أمانك | AMANAK", page_icon="logo.jpg", layout="centered")
st.image("logo.jpg", width=150)
st.markdown('''<style>
.stApp {background:#f0f6f8;color:#102b40;}
.block-container {max-width:850px;padding-top:2rem;padding-bottom:2rem;direction:rtl;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stVerticalBlockBorderWrapper"] {background:white;border-radius:20px;}
.stButton button {background:#087f83;color:white;border:0;border-radius:14px;min-height:52px;font-weight:bold;}
.hero {background:linear-gradient(125deg,#102b40,#087f83);color:white;padding:28px;border-radius:24px;margin-bottom:18px;}
.hero h1 {color:white;font-size:38px;margin:0;padding:0;}.hero p {margin:8px 0 0;color:#e0f5f5;}
.kicker {font-size:12px;letter-spacing:3px;direction:ltr;text-align:right;}
.result {background:white;border-radius:18px;padding:20px;border-right:6px solid var(--accent);margin:12px 0;}
.track {height:12px;background:#e2e8ef;border-radius:20px;overflow:hidden;margin:14px 0;direction:rtl;}
</style><div class="hero"><div class="kicker">AMANAK • SMART SAFETY</div><h1>🛡️ أمانك</h1><p>منظومة ذكية للكشف المبكر عن المخاطر</p></div>''',unsafe_allow_html=True)
st.caption('نسخة تجريبية • إدخال يدوي للبيانات • لا يوجد اتصال بأجهزة فعلية')
with st.form('devices'):
    st.subheader('01 | الأجهزة الذكية')
    with st.container(border=True):
        st.markdown('**⌚ الساعة الذكية**')
        oxygen=st.slider('قراءة الأكسجين (%)',0,100,96)
        gas=st.checkbox('مؤشرات غازات ضارة')
    with st.container(border=True):
        st.markdown('**🚗 كرسي السيارة الذكي**')
        accident=st.checkbox('مؤشر حادث مروري')
        response=st.checkbox('السائق مستجيب',value=True)
    with st.container(border=True):
        st.markdown('**🧤 القفاز الذكي**')
        injury=st.checkbox('مؤشرات إصابة جلدية')
    with st.container(border=True):
        st.markdown('**🛣️ الطرق الذكية**')
        road=st.checkbox('مؤشر حادث على الطريق')
    submitted=st.form_submit_button('تحليل جميع البيانات',type='primary',use_container_width=True)
if submitted:
    a=AmanakSystem(); a.smart_watch(oxygen,gas); a.smart_car_seat(accident,response); a.smart_glove(injury); a.smart_road(road)
    st.subheader('02 | لوحة النتائج')
    score = min(100, max(0, a.risk_score))

    color='#c03939' if score>=70 else '#c46b13' if score>=40 else '#a07800' if score else '#16805c'
    st.markdown(f'<div class="result" style="--accent:{color}"><strong>{a.calculate_risk()}</strong><h2 dir="ltr" style="color:{color}">{score} / 100</h2><div class="track"><div style="width:{score}%;height:100%;background:{color};border-radius:20px"></div></div>درجة الخطورة التجريبية — ليست احتمالاً مئوياً</div>',unsafe_allow_html=True)

    st.markdown('**التنبيهات**')
    for alert in a.alerts: st.warning(alert)
    if not a.alerts: st.success('لا توجد تنبيهات حسب البيانات المدخلة.')
else:
    st.info('أدخلي البيانات ثم اضغطي على زر التحليل لعرض النتائج.')
st.divider()
st.caption('أمانك | نموذج توعوي تجريبي، وليس جهاز كشف معتمدًا أو بديلًا عن خدمات الطوارئ والتقييم الطبي.')
