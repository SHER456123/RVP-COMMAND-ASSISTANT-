
import streamlit as st

st.set_page_config(
    page_title="RVP Dashboard 2.0",
    page_icon="🔴"
)

st.title("🔴 RVP COMMAND CENTER")
st.write("Innovation Without Limits")
st.divider()

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "completed" not in st.session_state:
    st.session_state.completed = []

menu = st.sidebar.selectbox(
    "MENU",
    ["Home", "Task Manager", "Motivation"]
)

if menu == "Home":

    st.header("Welcome to RVP!")

    st.metric("Total Tasks", len(st.session_state.tasks))

    st.metric("Completed", len(st.session_state.completed))

    st.success("RVP System Online!")

elif menu == "Task Manager":

    st.header("My Task Manager")

    task = st.text_input("Enter a new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)
            st.rerun()

    st.divider()

    for i, item in enumerate(st.session_state.tasks):

        col1, col2, col3 = st.columns(3)

        col1.write(item)

        if col2.button("Complete", key="complete" + str(i)):
            st.session_state.completed.append(item)
            st.session_state.tasks.pop(i)
            st.rerun()

        if col3.button("Delete", key="delete" + str(i)):
            st.session_state.tasks.pop(i)
            st.rerun()

    st.subheader("Completed Tasks")

    for item in st.session_state.completed:
        st.write("✅", item)

elif menu == "Motivation":

    st.header("RVP Motivation")

    st.write("🚀 Never stop learning.")
    st.write("🔥 Every expert was once a beginner.")
    st.write("💡 Innovation starts with an idea.")

