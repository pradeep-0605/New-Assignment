
import streamlit as st

# -------------------------------------------------
# STUDENT GRADE MANAGER
# -------------------------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
.main-title {
    font-size: 2.2rem;
    font-weight: 750;
    margin-bottom: 0.2rem;
}
.sub-title {
    color: #777777;
    margin-bottom: 1.5rem;
}
div[data-testid="stMetric"] {
    background: rgba(128,128,128,0.08);
    border: 1px solid rgba(128,128,128,0.18);
    padding: 16px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# -------------------------------------------------
# GRADE CALCULATION (DAY 2 GRADING SCALE)
# -------------------------------------------------

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# -------------------------------------------------
# SESSION STATE - PRESERVE STUDENT DATA
# -------------------------------------------------

if "students" not in st.session_state:
    st.session_state.students = []


# -------------------------------------------------
# APPLICATION HEADER
# -------------------------------------------------

st.markdown(
    '<div class="main-title">🎓 Student Grade Manager</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Add students, calculate grades, '
    'and monitor class performance.</div>',
    unsafe_allow_html=True
)

st.divider()


# -------------------------------------------------
# ADD STUDENT FORM
# -------------------------------------------------

st.subheader("Add a Student")

with st.form("add_student_form", clear_on_submit=True):

    name_col, mark_col, button_col = st.columns([2, 1, 1])

    with name_col:
        student_name = st.text_input(
            "Student name",
            placeholder="Enter student name"
        )

    with mark_col:
        student_mark = st.number_input(
            "Mark",
            min_value=0,
            max_value=100,
            value=0,
            step=1,
            help="Enter a mark between 0 and 100."
        )

    with button_col:
        st.markdown(
            "<div style='height: 28px;'></div>",
            unsafe_allow_html=True
        )

        submitted = st.form_submit_button(
            "➕ Add Student",
            use_container_width=True,
            type="primary"
        )

    if submitted:
        cleaned_name = student_name.strip()

        if not cleaned_name:
            st.error("Please enter the student's name.")

        elif not 0 <= student_mark <= 100:
            st.error("Mark must be between 0 and 100.")

        else:
            grade = get_grade(int(student_mark))

            st.session_state.students.append({
                "Name": cleaned_name,
                "Mark": int(student_mark),
                "Grade": grade
            })

            st.success(
                f"{cleaned_name} has been added successfully."
            )


st.divider()


# -------------------------------------------------
# CLASS PERFORMANCE METRICS
# -------------------------------------------------

st.subheader("Class Performance")

if st.session_state.students:

    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    class_average = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    average_col, highest_col, lowest_col = st.columns(3)

    average_col.metric(
        "Class Average",
        f"{class_average:.1f} / 100"
    )

    highest_col.metric(
        "Highest Mark",
        f"{highest_mark} / 100"
    )

    lowest_col.metric(
        "Lowest Mark",
        f"{lowest_mark} / 100"
    )

    st.divider()


    # -------------------------------------------------
    # STUDENT RESULTS TABLE
    # -------------------------------------------------

    st.subheader("Student Results")

    st.caption(
        f"Total students: {len(st.session_state.students)}"
    )

    st.dataframe(
        st.session_state.students,
        use_container_width=True,
        hide_index=True
    )

else:

    average_col, highest_col, lowest_col = st.columns(3)

    average_col.metric("Class Average", "—")
    highest_col.metric("Highest Mark", "—")
    lowest_col.metric("Lowest Mark", "—")

    st.info(
        "No students have been added yet. "
        "Use the form above to add the first student."
    )


# -------------------------------------------------
# GRADING SCALE REFERENCE
# -------------------------------------------------

with st.expander("View grading scale"):

    st.markdown("""
    | Mark Range | Grade |
    |:-----------|:-----:|
    | 90–100 | A |
    | 80–89 | B |
    | 70–79 | C |
    | 60–69 | D |
    | 0–59 | E |
    """)


st.caption(
    "Student Grade Manager • Built with Python and Streamlit"
)
