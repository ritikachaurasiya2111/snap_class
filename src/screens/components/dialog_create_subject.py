import streamlit as st
from src.screens.database.db import create_subject


@st.dialog("Create New Subject")
def create_subject_dialog(teacher_id):
    st.write("Enter the details for the new subject:")
    sub_id = st.text_input("Subject Code", placeholder="CS101")
    sub_name = st.text_input("Subject Name", placeholder=" Introduction toComputer Science")
    sub_section = st.text_input("Section", placeholder="A")


    if st.button("Create Subject Now", type="primary", width="stretch"):

       if sub_id and sub_name and sub_section:
        try:
            create_subject(sub_id, sub_name, sub_section, teacher_id)
            st.toast("Subject created successfully!")
            st.rerun()
        except Exception as e:
            st.error(f"Error: {str(e)}")

        else:
            st.warning("Please fill all the fields ")   
def get_teacher_subjects(teacher_id):
    response = supabase.table('subjects').select("*, subject_students(count), attendance_logs(timestamp)").eq("teacher_id", teacher_id).execute()
    subjects = response.data
    
    for sub in subjects:
        sub['total_students'] = sub.get("subjects_students", [{}])[0].get('count', 0) if sub.get('subject_students') else 0
        attendance = sub.get('attendance_logs', [])
        unique_sessions = len(set(log['timestamp'] for log in attendance)) 
        sub['total_attendance_sessions'] = unique_sessions

        sub.pop('subject_students', None)
        sub.pop('attendance_logs', None)
    return subjects      


  

    




