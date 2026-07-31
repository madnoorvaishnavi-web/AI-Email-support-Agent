from gmail.read_email import read_emails
from gmail.send_email import send_email
from gemini_reply import generate_reply


emails = read_emails()


for email in emails:

    sender = email["sender"]


    blocked_senders = [
        "openrouter.ai",
        "leetcode.com",
        "kaggle.com",
        "adobe.com",
        "google.com",
        "mailer-daemon",
        "no-reply",
        "noreply"
    ]


    blocked_subjects = [
        "delivery status notification",
        "failure",
        "undeliverable",
        "mail delivery"
    ]


    if any(
        word in sender.lower()
        for word in blocked_senders
    ) or any(
        word in email["subject"].lower()
        for word in blocked_subjects
    ):

        print(
            "Skipping:",
            sender,
            email["subject"]
        )

        continue



    print("----------------")

    print("Processing:")

    print(email["subject"])



    reply = generate_reply(
        email["body"]
    )



    send_email(
        email["sender"],
        "Re: " + email["subject"],
        reply
    )


    print("Reply sent!")

