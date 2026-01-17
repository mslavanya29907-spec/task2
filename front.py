import streamlit as st
import requests
from datetime import date


st.title("Create Task")

title = st.text_input("Title")
description = st.text_area("Description")
due_date = st.date_input("Due Date", value=None)
priority = st.selectbox("Priority", ["Low", "Medium", "High"])

if st.button("Create Task"):
    if title and priority:
     response = requests.post("", json={"title": title,
            "description": description,
            "due_date": str(due_date) if due_date else None,
            "priority": priority})

    if response.status_code == 200:
            st.success("Task created successfully")
    else:
            st.error("Failed to create task")


st.title("Edit Task")

task_id = st.number_input("Task ID", min_value=1, step=1)

title = st.text_input("Title")
description = st.text_area("Description")
due_date = st.date_input("Due Date", value=None)
priority = st.selectbox("Priority", ["Low", "Medium", "High"])
status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])

user_id = st.session_state.get("user_id", 1)

if st.button("Update Task"):
    payload = {}

    if title:
        payload["title"] = title
    if description:
        payload["description"] = description
    if due_date:
        payload["due_date"] = str(due_date)
    if priority:
        payload["priority"] = priority
    if status:
        payload["status"] = status

    response = requests.put("http://127.0.0.1:8000/upload"/{task_id}",params={"user_id": user_id}, json=payload)

    if response.status_code == 200:
        st.success("Task updated successfully")
    else:
        st.error("Failed to update task")


st.title("Delete Task")

task_id = st.number_input("Task ID", min_value=1, step=1)

user_id = st.session_state.get("user_id", 1)

if st.button("Delete Task"):
    if:
        response = requests.delete("http://127.0.0.1:8000/delete"/{task_id}",params={"user_id": user_id})

        if response.status_code == 200:
            st.success("Task deleted successfully")
        else:
            st.error("Deletion failed")
    else:
        st.warning("Warning")