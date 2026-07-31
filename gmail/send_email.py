from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

from email.mime.text import MIMEText
import base64
import os


SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]


def get_service():

    creds = None

    token_path = r"D:\EMAIL SUPPORT\credentials\token.json"
    credentials_path = r"D:\EMAIL SUPPORT\credentials\credentials.json"


    # Check existing token
    if os.path.exists(token_path):

        creds = Credentials.from_authorized_user_file(
            token_path,
            SCOPES
        )


    # Create new token if not available
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:

            creds.refresh(Request())

        else:

            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path,
                SCOPES
            )

            creds = flow.run_local_server(
                port=0
            )


        # Save token
        with open(token_path, "w") as token:

            token.write(
                creds.to_json()
            )


    service = build(
        "gmail",
        "v1",
        credentials=creds
    )


    return service



def send_email(receiver, subject, body):

    service = get_service()


    message = MIMEText(body)


    message["to"] = receiver
    message["subject"] = subject


    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()


    create_message = {
        "raw": encoded_message
    }


    send_message = service.users().messages().send(
        userId="me",
        body=create_message
    ).execute()


    print("----------------")
    print("Email sent successfully")
    print("Message ID:", send_message["id"])




if __name__ == "__main__":

    send_email(
        "madnoorvaishnavi@gmail.com",
        "AI Support Reply Test",
        """
Dear Customer,

Your request has been received successfully.

Our AI Support Agent will check your issue and update you soon.

Regards,
AI Support Agent
        """
    )