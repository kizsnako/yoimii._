import streamlit as st

st.set_page_config(page_title="Студент үлгерімі", page_icon="🎓")

st.title("🎓 Менің академиялық деңгейім")
st.subheader("update")
st.subheader("update2")
st.write("Бағаларыңызды белгілеп, қай деңгейде екеніңізді біліңіз!")

name = st.text_input("Студенттің аты-жөні")
math_grade = st.slider("📐 Математика", 0, 100, 50)
python_grade = st.slider("🐍 Python", 0, 100, 50)
web_grade = st.slider("🌐 Web бағдарламалау", 0, 100, 50)

if st.button("🚀 Орташа балды есептеу"):
    if name.strip() == "":
        st.warning("Аты-жөніңізді енгізіңіз.")
    else:
        grades = {
            "Математика": math_grade,
            "Python": python_grade,
            "Web": web_grade,
        }
        total = sum(grades.values())
        average = total / 3
        best = max(grades, key=grades.get)
        weak = min(grades, key=grades.get)

        st.subheader(f"Нәтиже: {name}")

        col1, col2, col3 = st.columns(3)
        col1.metric("Орташа балл", f"{average:.2f}")
        col2.metric("Ең жоғары баға", grades[best], best)
        col3.metric("Ең төмен баға", grades[weak], weak, delta_color="off")

        st.progress(average / 100)
        st.bar_chart({"Пән": list(grades.keys()), "Балл": list(grades.values())},
                     x="Пән", y="Балл")

        if average >= 85:
            st.success("🏆 Деңгейіңіз: Шебер. Өте жақсы нәтиже!")
            st.balloons()
        elif average >= 70:
            st.info("⭐ Деңгейіңіз: Білгір. Жақсы нәтиже!")
            st.write(f"Шебер деңгейіне дейін барлығы {85 * 3 - total} балл қалды.")
        elif average >= 50:
            st.warning("📚 Деңгейіңіз: Ізденуші. Қанағаттанарлық нәтиже.")
            st.write(f"Білгір деңгейіне дейін барлығы {70 * 3 - total} балл қалды.")
        else:
            st.error("💪 Деңгейіңіз: Бастаушы. Үлгерімді жақсарту қажет.")
            st.write(f"Ізденуші деңгейіне дейін барлығы {50 * 3 - total} балл қалды.")

