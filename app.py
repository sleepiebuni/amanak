st.success("لا توجد تنبيهات حسب البيانات المدخلة")
with reports:
st.subheader("تقارير السلامة")
if st.session_state.score is None:
st.info("لم يتم إجراء تحليل بعد")
else:
status_card()
st.metric("درجة الخطورة التجريبية", st.session_state.score)
st.metric("عدد التنبيهات", len(st.session_state.alerts))
st.write(st.session_state.risk)

with alerts:
st.subheader("مركز التنبيهات")
if st.session_state.score is None:
st.info("بانتظار إجراء التحليل")
elif st.session_state.alerts:
for alert in st.session_state.alerts:
st.warning(alert)
else:
st.success("لا توجد تنبيهات في المحاكاة")

with settings:
st.subheader("حول التطبيق")
st.image("logo.jpg", width=100)
st.write("AMANAK | أمانك")
st.write("الإصدار التجريبي 1.0")
st.write("منظومة ذكية للكشف المبكر عن المخاطر")
st.info("وضع التشغيل: المحاكاة والإدخال اليدوي")

st.divider()
st.caption(
"أمانك | نموذج توعوي تجريبي، وليس جهاز كشف معتمدًا "
"أو بديلًا عن خدمات الطوارئ والتقييم الطبي."
)
