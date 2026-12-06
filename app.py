import streamlit as st

st.set_page_config(page_title="CITY BEST COLLEGE - Faisalabad", page_icon="🎓")

st.title("🎓 CITY BEST COLLEGE")
st.subheader("Faisalabad | Class 11 - Result 2026")

results = {
    "190121": {"name": "Ahmad", "marks": "888 / 1100", "grade": "A+", "status": "PASS"},
    "190922": {"name": "Ali", "marks": "657 / 1100", "grade": "C", "status": "PASS"},
    "190923": {"name": "Ammar", "marks": "896 / 1100", "grade": "A+", "status": "PASS"},
    "190924": {"name": "Faisal", "marks": "701 / 1100", "grade": "B", "status": "PASS"},
    "190925": {"name": "Arman", "marks": "750 / 1100", "grade": "A", "status": "PASS"},
}

st.header("🔍 Apna Result Check Karein")
roll = st.text_input("Apna Roll Number Likhein (Masalan: 190121)")

if st.button("Result Dekhein"):
    if roll in results:
        r = results[roll]
        st.success(f"Naam: {r['name']}")
        st.write(f"**Marks:** {r['marks']}")
        st.write(f"**Grade:** {r['grade']}")
        st.write(f"**Status:** {r['status']}")
    else:
        st.error("Roll Number nahi mila! Dobara check karein.")

st.markdown("---")
st.header("📚 Courses")
st.write("FSc Pre-Medical | FSc Pre-Engineering | ICS | I.Com | FA")

st.header("📝 Admission Form")
name = st.text_input("Apna Naam")
phone = st.text_input("Mobile Number")
course = st.selectbox("Course", ["FSc Pre-Medical", "FSc Pre-Engineering", "ICS", "I.Com", "FA"])

if st.button("Apply Karein"):
    if name and phone:
        st.success(f"Shukriya {name}! Hum aapko {phone} pe call karein ge.")
    else:
        st.warning("Naam aur Mobile likhein.")

st.header("📞 Contact")
st.write("📍 Faisalabad, Punjab")
st.write("📱 0300-1234567")
st.write("© 2026 CITY BEST COLLEGE - Faisalabad")
