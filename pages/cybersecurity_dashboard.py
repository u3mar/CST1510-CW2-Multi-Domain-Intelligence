import streamlit as st
import plotly.express as px
from services.incident_manager import IncidentManager
from services.ai_service import AIService


def main():
    st.title("Cybersecurity Dashboard")

    # Check if user is logged in
    if not st.session_state.get("logged_in"):
        st.warning("You must log in first. Go to the Login page.")
        return

    username = st.session_state.get("username", "user")
    st.write(f"Welcome, **{username}**")

    # Create helpers
    incident_manager = IncidentManager()
    ai_service = AIService()

    # Get incidents as DataFrame
    df = incident_manager.get_all_incidents()

    if df.empty:
        st.info("No incidents in the database.")
        return

    # Show full table
    st.subheader("All incidents")
    st.dataframe(df, use_container_width=True)

    # Chart: incidents per severity
    st.subheader("Incidents by severity")
    severity_df = incident_manager.get_severity_counts()
    if not severity_df.empty:
        fig_severity = px.bar(
            severity_df,
            x="severity",
            y="count",
            title="Incidents per severity",
        )
        st.plotly_chart(fig_severity, use_container_width=True)
    else:
        st.info("No severity data to show.")

    # Chart: incidents per category
    st.subheader("Incidents by category")
    category_df = incident_manager.get_category_counts()
    if not category_df.empty:
        fig_category = px.bar(
            category_df,
            x="category",
            y="count",
            title="Incidents per category",
        )
        st.plotly_chart(fig_category, use_container_width=True)
    else:
        st.info("No category data to show.")

    # AI Assistant
    st.subheader("AI Security Assistant")

    user_question = st.text_area("Ask a question about these incidents:")

    if st.button("Ask AI"):
        if not user_question.strip():
            st.error("Please type a question first.")
        else:
            # Create small context from table
            context_text = incident_manager.get_simple_context_text()

            with st.spinner("AI is thinking..."):
                answer = ai_service.ask_cyber_assistant(
                    user_message=user_question,
                    context_text=context_text,
                )

            st.markdown("AI answer:")
            st.write(answer)

    # Close DB connection
    incident_manager.close()


if __name__ == "__main__":
    main()
