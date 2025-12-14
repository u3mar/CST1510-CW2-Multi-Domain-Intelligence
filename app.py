import streamlit as st

# Set page title and layout
st.set_page_config(
    page_title="Multi-Domain Intelligence Platform",
    layout="wide"
)


def main():
    # Main title
    st.title("Multi-Domain Intelligence Platform")

    # Short description of the project
    st.write(
        "This is my CST1510 Coursework 2 project. "
        "It is a simple web app for three domains:"
    )

    # List of domains
    st.markdown(
        "- **Cybersecurity** – work with security incidents\n"
        "- **IT Operations** – analyse IT support tickets\n"
        "- **Data Science** – view and explore datasets"
    )

    # Features of the system
    st.markdown("### Features")
    st.markdown(
        "- Secure login with username and password\n"
        "- SQLite database for users, incidents, tickets and datasets\n"
        "- Dashboards with tables and simple charts\n"
        "- Basic AI assistant using OpenAI API"
    )

    # Simple user.txt guide
    st.markdown("### How to use the app")
    st.write(
        "1. Open the Login page from the left menu.\n"
        "2. Log in with your username and password.\n"
        "3. Open Cybersecurity Dashboard to see incidents.\n"
        "4. Open IT Tickets Dashboard to see IT tickets.\n"
        "5. Open Datasets Overview to see datasets.\n"
        "6. Use the AI assistant on dashboards to ask questions."
    )


if __name__ == "__main__":
    main()
