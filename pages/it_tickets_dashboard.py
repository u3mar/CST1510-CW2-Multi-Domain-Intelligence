import streamlit as st
import plotly.express as px
from services.ticket_manager import TicketManager


def main():
    st.title("IT Tickets Dashboard")

    # Check login
    if not st.session_state.get("logged_in"):
        st.warning("Please log in first.")
        return

    ticket_manager = TicketManager()

    # ---------------- CREATE ----------------
    st.subheader("Add new IT ticket")

    with st.form("add_ticket_form"):
        status = st.selectbox("Status", ["Open", "In Progress", "Resolved", "Waiting for User"])
        priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
        assigned_to = st.text_input("Assigned to")
        category = st.text_input("Category")
        description = st.text_area("Description")

        submitted = st.form_submit_button("Add ticket")

        if submitted:
            ticket_manager.add_ticket(status, priority, assigned_to, category, description)
            st.success("Ticket added")
            st.rerun()

    # ---------------- READ ----------------
    df = ticket_manager.get_all_tickets()

    if df.empty:
        st.info("No IT tickets found.")
        ticket_manager.close()
        return

    st.subheader("All IT Tickets")
    st.dataframe(df, use_container_width=True)

    # ---------------- UPDATE (optional but recommended for full CRUD) ----------------
    if "id" in df.columns and "status" in df.columns:
        st.subheader("Update ticket status")

        ticket_id_to_update = st.selectbox("Select ticket ID", df["id"].tolist(), key="update_id")
        new_status = st.selectbox("New status", ["Open", "In Progress", "Resolved", "Waiting for User"], key="new_status")

        if st.button("Update status"):
            ticket_manager.update_ticket_status(int(ticket_id_to_update), new_status)
            st.success("Status updated")
            st.rerun()

    # ---------------- DELETE ----------------
    if "id" in df.columns:
        st.subheader("Delete ticket")

        ticket_to_delete = st.selectbox("Select ticket ID", df["id"].tolist(), key="delete_id")

        if st.button("Delete ticket"):
            ticket_manager.delete_ticket(int(ticket_to_delete))
            st.success("Ticket deleted")
            st.rerun()

    # ---------------- Charts ----------------
    st.subheader("Tickets by status")
    status_df = ticket_manager.get_status_counts()
    if not status_df.empty:
        fig = px.bar(status_df, x="status", y="count", title="Tickets per status")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Tickets by priority")
    priority_df = ticket_manager.get_priority_counts()
    if not priority_df.empty:
        fig = px.bar(priority_df, x="priority", y="count", title="Tickets per priority")
        st.plotly_chart(fig, use_container_width=True)

    ticket_manager.close()


if __name__ == "__main__":
    main()
