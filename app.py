import streamlit as st
import pandas as pd

st.set_page_config(page_title="NUS/NTU Study Tracker", page_icon="🎓")

st.title("🎓 NUS / NTU Scholarship Study Analyzer")
st.write("Track your academic grades and analyze your scholarship readiness.")

# Input Data di Sidebar
st.sidebar.header("👤 Student Profile")
name = st.sidebar.text_input("Your Name", "Hana")
target_uni = st.sidebar.selectbox("Target University", ["NUS (Singapore)", "NTU (Singapore)", "Other Top Global Uni"])

st.subheader("📝 Enter Your Latest Exam Scores")
col1, col2 = st.columns(2)
with col1:
    math = st.number_input("Mathematics", 0, 100, 92)
    physics = st.number_input("Physics / Informatics", 0, 100, 88)
with col2:
    english = st.number_input("English", 0, 100, 90)
    chemistry = st.number_input("Chemistry / Biology", 0, 100, 85)

# Hitung Statistik
scores = {
    "Mathematics": math,
    "Physics / Informatics": physics,
    "English": english,
    "Chemistry / Biology": chemistry
}
avg = sum(scores.values()) / len(scores)
best_sub = max(scores, key=scores.get)
weak_sub = min(scores, key=scores.get)

st.divider()

# Tampilkan Kartu Metrik & Grafik
m1, m2, m3 = st.columns(3)
m1.metric("Average Score", f"{avg:.1f}")
m2.metric("Strongest Subject", best_sub, f"{scores[best_sub]} pts")
m3.metric("Focus Area", weak_sub, f"{scores[weak_sub]} pts", delta_color="inverse")

st.subheader("📊 Subject Performance Chart")
df = pd.DataFrame(list(scores.items()), columns=["Subject", "Score"]).set_index("Subject")
st.bar_chart(df)

# Rekomendasi Strategi Beasiswa
st.subheader("💡 Scholarship Strategy Recommendation")
if avg >= 90:
    st.success(f"🔥 Amazing job, {name}! Your average ({avg:.1f}) is highly competitive for {target_uni} Fully Funded scholarships. Keep building GitHub projects!")
elif avg >= 80:
    st.info(f"👍 Solid progress toward {target_uni}! Focus on boosting **{weak_sub}** by +5 points next semester.")
else:
    st.warning(f"🚀 Keep pushing for {target_uni}! Dedicate extra daily study blocks specifically for **{weak_sub}**.")
