# pages/login_page.py
import streamlit as st
import controller


def render_login():

    # หัวข้อ
    st.markdown(
        "<h1 style='text-align:center;'>🔐 เข้าสู่ระบบ</h1>",
        unsafe_allow_html=True
    )

    # 👇 เพิ่มชื่อของคุณตรงนี้
    st.markdown(
        "<h3 style='text-align:center; font-weight:600;'>"
        "นายภาคิน นาวาเรือน 6740259123 ว.6706"
        "</h3>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    # ฟอร์ม Login
    with st.form("login_form"):
        username = st.text_input(
            "ชื่อผู้ใช้",
            placeholder="เช่น admin"
        )
        password = st.text_input(
            "รหัสผ่าน",
            type="password",
            placeholder="เช่น 1234"
        )
        submitted = st.form_submit_button("Login")

    # ตรวจสอบการเข้าสู่ระบบ
    if submitted:
        ok, msgs, user_info = controller.login(username, password)

        if not ok:
            for m in msgs:
                st.error(m)
        else:
            for m in msgs:
                st.success(m)

            st.session_state["is_logged_in"] = True
            st.session_state["user"] = user_info
            st.session_state["page"] = "books"
            st.rerun()