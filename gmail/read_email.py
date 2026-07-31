from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

import base64
import os
import re
from bs4 import BeautifulSoup


SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send"
]


def clean_text(text):

    # Remove extra spaces
    text = re.sub(
        r'\s+',
        ' ',
        text
    )

    # Remove unnecessary spaces around lines
    text = text.strip()

    return text



def extract_body(payload):

    if "parts" in payload:

        for part in payload["parts"]:

            mime_type = part["mimeType"]


            if mime_type == "text/plain":

                data = part["body"].get("data")

                if data:

                    text = base64.urlsafe_b64decode(
                        data
                    ).decode(
                        "utf-8",
                        errors="ignore"
                    )

                    return clean_text(text)



            elif mime_type == "text/html":

                data = part["body"].get("data")

                if data:

                    html = base64.urlsafe_b64decode(
                        data
                    ).decode(
                        "utf-8",
                        errors="ignore"
                    )


                    soup = BeautifulSoup(
                        html,
                        "html.parser"
                    )


                    text = soup.get_text(
                        separator=" "
                    )


                    return clean_text(text)



            elif "parts" in part:

                body = extract_body(part)

                if body:
                    return body


    else:

        data = payload["body"].get("data")

        if data:

            text = base64.urlsafe_b64decode(
                data
            ).decode(
                "utf-8",
                errors="ignore"
            )

            return clean_text(text)



    return ""



def get_service():

    creds = None

    token_path = r"D:\EMAIL SUPPORT\credentials\token.json"


    if os.path.exists(token_path):

        creds = Credentials.from_authorized_user_file(
            token_path,
            SCOPES
        )


    if not creds or not creds.valid:


        if creds and creds.expired and creds.refresh_token:

            creds.refresh(
                Request()
            )


        else:

            flow = InstalledAppFlow.from_client_secrets_file(
                r"D:\EMAIL SUPPORT\credentials\credentials.json",
                SCOPES
            )


            creds = flow.run_local_server(
                port=0
            )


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




def read_emails():

    service = get_service()


    result = service.users().messages().list(
        userId="me",
        labelIds=["UNREAD"],
        maxResults=5
    ).execute()


    messages = result.get(
        "messages",
        []
    )


    emails = []


    for msg in messages:


        email = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()


        headers = email["payload"]["headers"]


        sender = ""
        subject = ""
        date = ""


        for header in headers:

            if header["name"] == "From":
                sender = header["value"]
                if "<" in sender and ">" in sender:
                    sender = sender.split("<")[1].split(">")[0]
                else:
                    sender = sender.split()[-1]


            elif header["name"] == "Subject":

                subject = header["value"]


            elif header["name"] == "Date":

                date = header["value"]



        body = extract_body(
            email["payload"]
        )


        emails.append(
            {
                "email_id": msg["id"],
                "sender": sender,
                "subject": subject,
                "body": body,
                "date": date
            }
        )


    return emails[:1]




if __name__ == "__main__":


    emails = read_emails()


    for email in emails:

        print("----------------")

        print(
            "Sender:",
            email["sender"]
        )


        print(
            "Subject:",
            email["subject"]
        )


        print(
            "Body:"
        )


        print(
            email["body"]
        )