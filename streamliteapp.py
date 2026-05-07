import streamlit as st
import requests

st.title("Messenger App")
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background-color: #111;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Login ----------------

if "user" not in st.session_state:

    option = st.selectbox("Choose", ["Login", "Register"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button(option):

        url = f"http://127.0.0.1:8000/{option.lower()}"

        response = requests.post(
            url,
            data={"username": username, "password": password}
        )

        message = response.json()["message"]

        st.success(message)

        if message == "Login Successful":
            st.session_state.user = username
            st.rerun()


# ---------------- User List ----------------

if "user" in st.session_state and "chat_user" not in st.session_state:

    st.header(f"Welcome {st.session_state.user}")

    response = requests.get(
        "http://127.0.0.1:8000/users",
        params={"current_user": st.session_state.user}
    )

    users = response.json()["users"]

    st.subheader("Users")

    for user in users:
        if st.button(user[0]):
            st.session_state.chat_user = user[0]
            st.rerun()


# ---------------- Chat Screen ----------------

if "chat_user" in st.session_state:

    col1, col2 = st.columns([1, 3])

# ---------------- Left Sidebar ----------------

    with col1:

        st.subheader("Users")

        response = requests.get(
            "http://127.0.0.1:8000/users",
            params={"current_user": st.session_state.user}
        )

        users = response.json()["users"]

        for user in users:
            if st.button(user[0]):
                st.session_state.chat_user = user[0]
                st.rerun()


    # ---------------- Chat Area ----------------

    with col2:

        if "chat_user" in st.session_state:

            st.subheader(f"Chat with {st.session_state.chat_user}")

            message = st.text_input("Message")

            if st.button("Send"):
                requests.post(
                    "http://127.0.0.1:8000/send",
                    data={
                        "sender": st.session_state.user,
                        "receiver": st.session_state.chat_user,
                        "message": message
                    }
                )

            response = requests.get(
                "http://127.0.0.1:8000/messages",
                params={
                    "user1": st.session_state.user,
                    "user2": st.session_state.chat_user
                }
            )

            msgs = response.json()["messages"]
            if "suggest_msg" not in st.session_state:
                st.session_state.suggest_msg = None

            for msg in msgs:

                col1, col2 = st.columns([9,1])

                # ---------------- Message Bubble ----------------

                with col1:

                    if msg[1] == st.session_state.user:
                        st.markdown(
                            f"""
                            <div style='
                            text-align:right;
                            background:#DCF8C6;
                            color:black;
                            padding:10px;
                            margin:4px;
                            border-radius:12px;
                            width:fit-content;
                            margin-left:auto'>
                            {msg[3]}
                            <br>
                            <span style="font-size:10px;color:gray;">
                            {msg[4]}
                            </span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    else:
                        st.markdown(
                            f"""
                            <div style='
                            background:#FFFFFF;
                            color:black;
                            padding:10px;
                            margin:4px;
                            border-radius:12px;
                            width:fit-content'>
                            {msg[3]}
                            <br>
                            <span style="font-size:10px;color:gray;">
                            {msg[4]}
                            </span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )


                # ---------------- Three Dot Menu ----------------

                with col2:

                    if msg[1] == st.session_state.user:

                        with st.popover("⋮"):

                            if st.button("✏ Edit", key=f"edit_btn_{msg[0]}"):
                                st.session_state[f"edit_{msg[0]}"] = True

                            if st.button("🗑 Delete", key=f"del_btn_{msg[0]}"):

                                requests.delete(
                                    f"http://127.0.0.1:8000/delete/{msg[0]}"
                                )

                                st.rerun()

                    else:

                        with st.popover("⋮"):

                            if st.button("💡 Suggest Reply", key=f"suggest_{msg[0]}"):
                                st.session_state.suggest_msg = msg[0]


                # ---------------- Edit Box ----------------

                # ---------------- Edit Box ----------------

                if st.session_state.get(f"edit_{msg[0]}", False):

                    new_msg = st.text_input(
                        "Edit message",
                        value=msg[3],
                        key=f"edit_text_{msg[0]}"
                    )

                    col_save, col_cancel = st.columns(2)

                    with col_save:
                        if st.button("Save", key=f"save_{msg[0]}"):

                            requests.put(
                                "http://127.0.0.1:8000/edit",
                                data={
                                    "msg_id": msg[0],
                                    "new_msg": new_msg
                                }
                            )

                            del st.session_state[f"edit_{msg[0]}"]
                            st.rerun()

                    with col_cancel:
                        if st.button("Cancel", key=f"cancel_{msg[0]}"):
                            del st.session_state[f"edit_{msg[0]}"]
                            st.rerun()


                # ---------------- Suggest Reply ----------------

                if st.session_state.suggest_msg == msg[0]:

                    st.write("Choose tone:")

                    tones = [
                        "Professional",
                        "Romantic",
                        "Friendly",
                        "Formal",
                        "Sarcastic"                        ]

                    cols = st.columns(5)

                    for i, tone in enumerate(tones):

                        with cols[i]:

                            if st.button(tone, key=f"{tone}_{msg[0]}"):

                                response = requests.post(
                                    "http://127.0.0.1:8000/suggest",
                                    data={
                                        "message": msg[3],
                                        "tone": tone
                                    }
                                )

                                st.write(response.text)