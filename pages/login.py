import streamlit as st
from services.auth import AuthService

# Create one auth service object
auth = AuthService()


def main():
    st.title("Login")

    st.write("Please enter your username and password.")

    # Input fields
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    # Button for login
    if st.button("Login"):
        user = auth.login(username, password)

        if user:
            # Save login state in session
            st.session_state["logged_in"] = True
            st.session_state["username"] = user.username
            st.session_state["role"] = user.role
            st.success("Login successful. You can open the dashboards now.")
        else:
            st.error("Invalid username or password.")


if __name__ == "__main__":
    main()
