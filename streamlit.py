import streamlit as st

# عنوان التطبيق
st.title("اختبار عناصر Streamlit التفاعلية")
st.write("هذا التطبيق يعرض كيفية استخدام أدوات الإدخال المختلفة.")

st.divider()  # خط فاصل للتنظيم

# 1. مدخل نصي (text_input)
name = st.text_input("أدخل اسمك الكامل:", placeholder="مثلاً: أحمد محمد")

# 2. مدخل أرقام (number_input)
age = st.number_input("أدخل عمرك:", min_value=1, max_value=100, value=25)

# 3. زر اختيار راديو (radio)
gender = st.radio("اختر الجنس:", ["ذكر", "أنثى", "أفضل عدم التصريح"])

# 4. قائمة اختيار منسدلة (selectbox)
job = st.selectbox(
    "ما هو مجال عملك؟",
    ["البرمجة", "التصميم", "التسويق", "التعليم", "أخرى"]
)

# 5. منزلق الأرقام (slider)
experience = st.slider("سنوات الخبرة:", 0, 40, 5)

# 6. منزلق الاختيارات (select_slider)
level = st.select_slider(
    "حدد مستواك المهني:",
    options=["مبتدئ", "متوسط", "متقدم", "خبير"]
)

# 7. زر الضغط (button)
if st.button("عرض البيانات الملخصة"):
    st.success(f"تم استقبال البيانات بنجاح يا {name}!")

    # عرض النتائج في جدول أو نصوص
    st.subheader("ملخص بياناتك:")
    st.write(f"**العمر:** {age}")
    st.write(f"**الجنس:** {gender}")
    st.write(f"**المجال:** {job}")
    st.write(f"**الخبرة:** {experience} سنوات")
    st.write(f"**المستوى:** {level}")

# ملاحظة إضافية عن select (عادة يقصد بها multiselect في ستريم ليت)
hobbies = st.multiselect("اختر هواياتك المفضلة:", ["الرياضة", "القراءة", "السفر", "التصوير"])