import sys
import os

# Add parent directory to path to allow importing modules from project root
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

import streamlit as st

# Import the existing modules
from gmail.read_email import read_emails
from gemini_reply import generate_reply
from gmail.send_email import send_email

# Page configuration
st.set_page_config(
    page_title="AI Email Support Agent",
    layout="wide"
)

# Header
st.title("🤖 AI Email Support Agent")
st.write(
    "Automatically reads emails and generates AI-powered replies"
)

st.divider()

# Initialize session state variables to track generated replies and status
if "replies" not in st.session_state:
    st.session_state.replies = {}
if "replied_ids" not in st.session_state:
    st.session_state.replied_ids = set()

# Read emails from Gmail
try:
    emails = read_emails()
except Exception as e:
    st.error(f"Error fetching emails: {e}")
    emails = []

st.subheader("📧 Customer Emails")

# If no emails found
if len(emails) == 0:
    st.info("No unread emails found")
else:
    for email in emails:
        email_id = email["email_id"]
        
        # Determine status
        status = "Replied" if email_id in st.session_state.replied_ids else "Pending"
        
        st.markdown("---")

        # Customer Email Section Header
        st.subheader("📩 Customer Email")

        # Display Sender, Subject, and Status in columns
        col1, col2, col3 = st.columns(3)

        with col1:
            st.write("👤 **Sender**")
            st.info(email["sender"])

        with col2:
            st.write("📌 **Subject**")
            st.info(email["subject"])

        with col3:
            st.write("⚡ **Status**")
            if status == "Replied":
                st.success("Replied")
            else:
                st.warning("Pending")

        # Display Customer Message
        st.write("💬 **Customer Message**")
        st.info(email["body"] if email["body"].strip() else "[No readable plain text body]")

        # Check if an AI reply has been generated for this email ID
        if email_id in st.session_state.replies:
            result = st.session_state.replies[email_id]
            category = result["category"]
            priority = result["priority"]
            reply = result["reply"]

            # Display Category and Priority side by side
            col_cat, col_prio = st.columns(2)
            with col_cat:
                st.subheader("📂 Category")
                st.success(category)
            with col_prio:
                st.subheader("⚡ Priority")
                st.warning(priority)

            # Display AI Reply
            st.subheader("✉️ AI Reply")
            st.success(reply)

            # Display Send Reply Button if status is Pending
            if status == "Pending":
                if st.button("📤 Send Reply", key="send_" + email_id):
                    with st.spinner("AI is sending reply..."):
                        try:
                            send_email(
                                email["sender"],
                                "Re: " + email["subject"],
                                reply
                            )
                            st.session_state.replied_ids.add(email_id)
                            st.toast("Email sent successfully!")
                            st.rerun()  # Rerun to update Status column to "Replied" and hide send button
                        except Exception as err:
                            st.error(f"Error sending email: {err}")
        else:
            # Display Generate AI Reply Button only if status is Pending
            if status == "Pending":
                if st.button("🤖 Generate AI Reply", key="gen_" + email_id):
                    with st.spinner("AI is generating reply..."):
                        result = generate_reply(email["body"])
                        st.session_state.replies[email_id] = result
                        st.rerun()  # Rerun to show Category, Priority, Reply, and Send Reply button