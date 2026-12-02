import streamlit as st
from amanak import AmanakSystem
from pathlib import Path
from html import escape

logo = Path(__file__).with_name('logo.jpg')
st.set_page_config(page_title='أمانك | AMANAK', page_icon=str(logo) if logo.exists() else '🛡️', layout='centered')
st.markdown('''<style>
.stApp {background:#0e1828;color:white;}
.block-container {max-width:750px;direction:rtl;padding:2rem 1rem 6rem;}
[data-testid="stHeader"] {background:transparent;}
h1,h2,h3,p,label,[data-testid="stMetricValue"] {color:white !important;}
[data-testid="stCaptionContainer"] p {color:#b4bfcc !important;}
[data-testid="stVerticalBlockBorderWrapper"], [data-testid="stVerticalBlockBorderWrapper"] > div {border-radius:22px;}
[data-testid="stVerticalBlockBorderWrapper"] {background:#172b3e;border-color:#172b3e;}
[data-testid="stForm"] {border:0;padding:0;}
.stButton button,.stFormSubmitButton button {background:#13877f !important;color:white !important;border:0;border-radius:16px;min-height:55px;font-weight:bold;width:100%;}
.stButton button *, .stFormSubmitButton button * {color:white !important;}
.hero {text-align:center;padding:8px 0 20px;}
.hero h1 {font-size:clamp(36px,8vw,60px);margin:0;}
.hero h2 {color:#45d5c3 !important;font-size:clamp(23px,5vw,34px);}
.status {background:#153747;border-radius:24px;padding:22px;margin-bottom:18px;}
.status p {color:#b4bfcc !important;margin:0;}
.notice {background:#13877f;color:white !important;border-radius:16px;padding:16px;margin:10px 0;font-weight:600;}
.device {color:#45d5c3;font-size:27px;}
[data-testid="stRadio"] > div[role="radiogroup"] {display:flex;justify-content:space-around;flex-wrap:nowrap;gap:4px;}
[data-testid="stRadio"] label {background:#172b3e;border-radius:12px;padding:10px 6px;}
[data-testid="stRadio"] label p {font-size:14px;}
@media(max-width:600px){[data-testid="stHorizontalBlock"] {flex-wrap:nowrap !important;gap:8px;} [data-testid="stColumn"] {min-width:0 !important;flex:1 1 0 !important;width:0 !important;} h3 {font-size:17px !important;} [data-testid="stRadio"] label p {font-size:11px;} }
</style>''',unsafe_allow_html=True)
if 'result' not in st.session_state:
    st.session_state.result = None
st.markdown('<div class="hero"><h1>AMANAK</h1><h2>منظومة أمانك الذكية</h2></div>',unsafe_allow_html=True)
st.caption('نسخة تجريبية • محاكاة وإدخال يدوي')

def notice(message):
    st.markdown(f'<div class="notice">{escape(str(message))}</div>',unsafe_allow_html=True)

def status_card():
    r = st.session_state.result
    if r is None:
        title, color, detail = 'بانتظار التحليل','#45d5c3','أدخلي البيانات ثم اضغطي تحليل مؤشرات السلامة'
    elif r['score'] == 0 and not r['alerts']:
        title, color, detail = 'الوضع آمن','#45d5c3','لا توجد تنبيهات في المحاكاة'
    else:
        title, color, detail = 'مؤشرات تستدعي الانتباه','#ffb45c',f"عدد التنبيهات: {len(r['alerts'])}"
    st.markdown(f'<div class="status"><p>حالة السلامة العامة — مثال تجريبي</p><h2 style="color:{color} !important">{title}</h2><p>{detail}</p></div>',unsafe_allow_html=True)

# Keep all inputs and analysis on the home page.
home,reports,alerts,settings = st.tabs(['⌂ الرئيسية','◷ التقارير','♧ التنبيهات','⚙ الإعدادات'])
with home:
    status = st.container()
    with st.form('devices'):
        c1,c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                st.markdown('<span class="device">⌚</span>',unsafe_allow_html=True)
                st.subheader('الساعة الذكية')
                st.caption('المؤشرات الحيوية')
                oxygen = st.slider('الأكسجين (%)',0,100,96)
                gas = st.checkbox('غازات ضارة')
        with c2:
            with st.container(border=True):
                st.markdown('<span class="device">🚘</span>',unsafe_allow_html=True)
                st.subheader('الكرسي الذكي')
                st.caption('سلامة السائق')
                accident = st.checkbox('حادث مروري')
                response = st.checkbox('السائق مستجيب',value=True)
        c3,c4 = st.columns(2)
        with c3:
            with st.container(border=True):
                st.markdown('<span class="device">✋</span>',unsafe_allow_html=True)
                st.subheader('القفاز الذكي')
                st.caption('مؤشرات الإصابة')
                injury = st.checkbox('إصابة جلدية')
        with c4:
            with st.container(border=True):
                st.markdown('<span class="device">♧</span>',unsafe_allow_html=True)
                st.subheader('الطرق الذكية')
                st.caption('سلامة الطريق')
                road = st.checkbox('حادث على الطريق')
        submitted = st.form_submit_button('تحليل مؤشرات السلامة',use_container_width=True)
    if submitted:
        a = AmanakSystem()
        a.smart_watch(oxygen,gas)
        a.smart_car_seat(accident,response)
        a.smart_glove(injury)
        a.smart_road(road)
        risk = a.calculate_risk()
        st.session_state.result = dict(score=min(100,max(0,a.risk_score)),risk=risk,alerts=list(a.alerts))
    with status:
        status_card()
    result = st.session_state.result
    if result is not None:
        st.subheader('نتائج التحليل')
        st.metric('درجة الخطورة التجريبية — من 100',result['score'])
        st.progress(float(result['score'])/100)
        notice(result['risk'])
        for alert in result['alerts']:
            notice(alert)
        if not result['alerts']:
            notice('لا توجد تنبيهات حسب البيانات المدخلة')
with reports:
    st.subheader('تقارير السلامة')
    if result is None:
        notice('لم يتم إجراء تحليل بعد')
    else:
        status_card()
        st.metric('درجة الخطورة التجريبية',result['score'])
        st.metric('عدد التنبيهات',len(result['alerts']))
        notice(result['risk'])
with alerts:
    st.subheader('🔔 مركز التنبيهات')
    if result is None:
        notice('بانتظار إجراء التحليل')
    elif result['alerts']:
        for alert in result['alerts']:
            notice(alert)
    else:
        notice('لا توجد تنبيهات في المحاكاة')
with settings:
    st.subheader('⚙️ حول التطبيق')
    if logo.exists():
        st.image(str(logo),width=100)
    st.write('AMANAK | أمانك')
    st.write('الإصدار التجريبي 1.0')
    st.write('منظومة ذكية للكشف المبكر عن المخاطر')
    notice('وضع التشغيل: المحاكاة والإدخال اليدوي')
st.divider()
st.caption('مشروع تخرج | AMANAK ©')
st.caption('نموذج تجريبي غير متصل بأجهزة فعلية، وليس نظام كشف معتمدًا أو بديلًا عن خدمات الطوارئ والتقييم الطبي.')



