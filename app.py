import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import os
st.set_page_config(
    page_title="AI Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)
# ---------------- STUDENT DATABASE ----------------

students = {

    "aqib": {
        "password": "1234",
        "name": "Aqib Jan Khan",
        "roll": "BCA001",
        "course": "Btech"
    },

    "rohit": {
        "password": "1234",
        "name": "Rohit Kumar",
        "roll": "BCA002",
        "course": "BCA"
    },

    "arbaaz": {
        "password": "1234",
        "name": "Arbaaz Malik",
        "roll": "BCA003",
        "course": "BCA"
    },

    "aman": {
        "password": "1234",
        "name": "Aman Sharma",
        "roll": "BCA004",
        "course": "Btech"
    },

    "sana": {
        "password": "1234",
        "name": "Sana Malik",
        "roll": "BCA005",
        "course": "BCA"
    },

    "arnit": {
        "password": "1234",
        "name": "Arnit chauhan",
        "roll": "BCA006",
        "course": "Btech"
    },

    "aisha": {
        "password": "1234",
        "name": "Aisha Khan",
        "roll": "BCA007",
        "course": "BCA"
    },

    "imran": {
        "password": "1234",
        "name": "Imran Ahmad",
        "roll": "BCA008",
        "course": "BCA"
    },

    "arbash": {
        "password": "1234",
        "name": "Arbash Khan",
        "roll": "BCA009",
        "course": "BCA"
    },

    "arjun": {
        "password": "1234",
        "name": "Arjun Singh",
        "roll": "BCA010",
        "course": "BCA"
    }

}
# ---------------- LOGIN ----------------
# ---------------- LOGIN ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🎓 Student Performance Prediction System")
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        username = username.strip().lower()
        password = password.strip()

        if username in students and password == students[username]["password"]:

            st.session_state.logged_in = True
            st.session_state.student = students[username]
            st.session_state.username = username

            st.rerun()

        else:
            st.error("❌ Invalid Username or Password")

    st.stop()
# ---------------- PAGE CONFIG ----------------


# ---------------- LOAD MODEL ----------------
model = joblib.load("model.pkl")

# ---------------- HEADER ----------------
st.title("🎓 AI-Driven Student Performance Prediction System")
st.write("### Internship Project using Machine Learning")

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 Student Performance Predictor")
st.sidebar.success("Internship Project")

st.sidebar.markdown("---")

student = st.session_state.student

name = student["name"]
roll = student["roll"]
course = student["course"]

st.sidebar.text_input(
    "Student Name",
    value=name,
    disabled=True
)

st.sidebar.text_input(
    "Roll Number",
    value=roll,
    disabled=True
)

st.sidebar.text_input(
    "Course",
    value=course,
    disabled=True
)

st.sidebar.markdown("---")
st.sidebar.info("Python | Streamlit | Machine Learning")

# ---------------- INPUTS ----------------
st.header("Enter Student Details")

col1, col2 = st.columns(2)

with col1:

    study = st.slider(
        "📚 Study Hours (Per Day)",
        0,
        10,
        5
    )

    attendance = st.slider(
        "📅 Attendance (%)",
        0,
        100,
        80
    )

with col2:

    marks = st.slider(
        "📝 Previous Marks",
        0,
        100,
        70
    )

    assignment = st.slider(
        "📖 Assignment Score",
        0,
        100,
        80
    )

# ---------------- PREDICT BUTTON ----------------
if st.button("🔍 Predict Result"):

    input_data = pd.DataFrame(
        [[study, attendance, marks, assignment]],
        columns=[
            "StudyHours",
            "Attendance",
            "PreviousMarks",
            "Assignments"
        ]
    )

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    pass_prob = probability[0][1] * 100
    fail_prob = probability[0][0] * 100

    st.markdown("---")

    # Prediction
    if prediction[0] == 1:
        st.success("✅ Student is likely to PASS")
        st.balloons()
    else:
        st.error("❌ Student is likely to FAIL")

    # Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Study Hours", study)

    col2.metric("Attendance", f"{attendance}%")

    col3.metric("Marks", marks)

    # Confidence
    st.subheader("Prediction Confidence")

    st.write(f"✅ Pass Probability : **{pass_prob:.2f}%**")

    st.write(f"❌ Fail Probability : **{fail_prob:.2f}%**")

    # Performance Score
    score = (study * 10 + attendance + marks + assignment) / 4

    st.subheader("Overall Performance")

    st.progress(int(score))

    st.write(f"Performance Score : **{score:.1f}/100**")

    # Student Summary
    st.subheader("Student Summary")

    st.info(f"""
**Name:** {name}

**Roll Number:** {roll}

**Course:** {course}
""")

    # Chart
    st.subheader("Performance Analysis")

    fig, ax = plt.subplots(figsize=(6,4))

    labels = [
        "Study",
        "Attendance",
        "Marks",
        "Assignment"
    ]

    values = [
        study * 10,
        attendance,
        marks,
        assignment
    ]

    ax.bar(labels, values)

    ax.set_ylim(0,100)

    ax.set_ylabel("Score")

    st.pyplot(fig)

    # Recommendation
    st.subheader("Recommendations")

    if prediction[0] == 1:

        st.success("""
✔ Excellent Performance

✔ Maintain attendance

✔ Continue regular study

✔ Keep completing assignments
""")

    else:

        st.warning("""
• Increase Study Hours

• Improve Attendance

• Practice Daily

• Submit Assignments on Time

• Revise Previous Topics
""")

    # Save History
    history = pd.DataFrame([{
        "Username": st.session_state.username,

        "Name": name,

        "Roll Number": roll,

        "Course": course,

        "Study Hours": study,

        "Attendance": attendance,

        "Marks": marks,

        "Assignment": assignment,

        "Prediction": "PASS" if prediction[0]==1 else "FAIL"

    }])

    if os.path.exists("history.csv"):

        history.to_csv(
            "history.csv",
            mode="a",
            header=False,
            index=False
        )

    else:

        history.to_csv(
            "history.csv",
            index=False
        )

    st.success("Prediction Saved Successfully")

    st.download_button(
        label="📄 Download Prediction Report",
        data=history.to_csv(index=False),
        file_name="Prediction_Report.csv",
        mime="text/csv"
    )

# ---------------- HISTORY ----------------

if os.path.exists("history.csv"):

    st.markdown("---")

    st.subheader("📜 Prediction History")

    data = pd.read_csv("history.csv")

    st.dataframe(data, use_container_width=True)
    st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout"):

    st.session_state.logged_in = False

    st.rerun()

# ---------------- FOOTER ----------------

st.markdown("---")

st.caption("Developed by Aqib Jan Khan")

st.caption("AI-Driven Student Performance Prediction System")

st.caption("Python • Streamlit • Scikit-Learn")