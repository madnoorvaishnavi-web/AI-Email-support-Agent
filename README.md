# AI-Powered Email Support Agent

An intelligent customer support automation agent that integrates the **Google Gmail API** and the **Google Gemini 1.5 Flash** model. It automatically reads unread customer support emails, classifies their issues, determines priority, drafts response replies, and provides an interactive Streamlit-based web dashboard to manage and send replies.

---

## 1. Abstract
In modern e-commerce and enterprise environments, customer support quality and response times directly impact customer satisfaction. This project develops an **AI-Powered Email Support Agent** using Python. The system connects to a target Gmail account via OAuth 2.0 to fetch unread support queries. Using advanced prompt engineering with Google’s Gemini-1.5-flash large language model, the system analyzes the message bodies to detect their categories (e.g., Refund, Payment, or Account issues) and priority levels (High, Medium, Low). It then drafts contextually relevant, professional support email replies. A user-friendly Streamlit dashboard allows support operators to review the classified messages, inspect the AI-generated replies, and send them back to customers with a single click.

## 2. Problem Statement
Manual triage and response in customer support centers create bottlenecks. Support staff must read through every incoming message, categorize them manually, determine priority, and draft highly repetitive replies. This process is:
- Slow and prone to human delay.
- Inefficient for ticket prioritization, leading to delayed high-priority responses.
- Costly to scale during peak transaction seasons.

An automated solution is needed to perform real-time triage, classification, and drafting, while keeping human operators in the loop for final quality checks.

## 3. Objectives
- **Automated Triage**: Automatically scan, fetch, and isolate unread customer emails.
- **Intelligent Classification**: Use generative AI to detect ticket categories and priority levels instantly.
- **Contextual Drafting**: Draft professional, natural language replies tailored to specific customer problems.
- **Human-in-the-Loop Control**: Provide a streamlined, interactive dashboard for reviewing, editing, and executing email dispatches.
- **Secure Integration**: Maintain strict, secure connection protocols via OAuth 2.0 and API keys.

## 4. Features
- **OAuth 2.0 Secure Gmail Connection**: Integrates Google API OAuth for authenticated reading and sending of emails.
- **Stateful Streamlit UI**: Fully responsive operational dashboard designed to prevent button-state resets using Streamlit's `session_state`.
- **Intelligent Classification & Categorization**: Groups queries into standard labels: `PAYMENT ISSUE`, `ORDER ISSUE`, `REFUND ISSUE`, `ACCOUNT ISSUE`, or `GENERAL QUERY`.
- **Urgency Detection**: Labels issues as `HIGH`, `MEDIUM`, or `LOW` priority for SLA compliance.
- **Recursive Email Body Parser**: Extracts clean plain text content from nested multi-part MIME messages, utilizing `BeautifulSoup` for HTML fallbacks.
- **Robust Exception Handling & Fail-Safes**: Safe JSON generation parameters ensure the dashboard runs uninterrupted even if API requests hit rate limits or return unexpected response structures.

## 5. Architecture
The application runs on a clean modular architecture separating authentication, classification logic, UI state management, and direct email transmission:

```
                  ┌──────────────────────┐
                  │   Streamlit Web UI   │
                  │  (dashboard/app.py)  │
                  └──────────┬───────────┘
                             │ (Imports & Triggers)
                             ▼
     ┌────────────────────────────────────────────────┐
     │           AI Email Agent Controller            │
     └───────┬───────────────────────────────┬────────┘
             │ (Fetches & Sends)             │ (Analyzes Content)
             ▼                               ▼
    ┌─────────────────┐             ┌─────────────────┐
    │    Gmail API    │             │   Gemini API    │
    │ (gmail/read.py  │             │ (gemini_reply.py│
    │  gmail/send.py) │             │  using .env)    │
    └────────┬────────┘             └─────────────────┘
             │ (OAuth 2.0)
             ▼
    ┌─────────────────┐
    │  Google Cloud   │
    │ (Mail Servers)  │
    └─────────────────┘
```

## 6. Workflow
1. **Gmail Fetching**: The `gmail/read_email.py` module authenticates via `credentials/credentials.json` and fetches all unread emails.
2. **Dashboard Render**: The `dashboard/app.py` script renders the dashboard, listing all pending messages in card containers.
3. **AI Classification**: When the user clicks **Generate AI Reply**:
   - The message text is sent to the Gemini 1.5 Flash API.
   - The model categorizes and prioritizes the email, and generates a draft reply.
   - This information is cached in Streamlit `session_state` and rendered in the dashboard.
4. **Outbox Dispatch**: The user clicks **Send Reply**. The `gmail/send_email.py` module builds a MIME message and dispatches it through Gmail's server, marking the status as **Replied**.

## 7. Technologies Used
- **Programming Language**: Python 3.13
- **Web Interface**: Streamlit (v1.35.0+)
- **LLM Engine**: Google Gemini API (`google-generativeai`)
- **API Core**: Google API Python Client & OAuthLib
- **Text Parser**: BeautifulSoup4
- **Configuration**: Python-Dotenv

## 8. Installation Steps

1. **Clone or Navigate to the Directory**:
   Ensure you are working in your project directory:
   ```bash
   cd "d:/EMAIL SUPPORT"
   ```

2. **Install Required Packages**:
   Install all dependencies listed in the requirements file:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment variables**:
   Copy the sample environment file and enter your Google Gemini API Key:
   ```bash
   copy .env.example .env
   ```
   Open the `.env` file and enter your key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

4. **Add Google OAuth Credentials**:
   - Enable the **Gmail API** on your Google Cloud Console.
   - Create an OAuth Desktop Client credential, download the JSON file, and save it exactly as:
     `d:\EMAIL SUPPORT\credentials\credentials.json`

## 9. How to Run
Launch the Streamlit dashboard by executing the following command from the project root:
```bash
streamlit run dashboard/app.py
```
*(On first execution, a browser tab will open requesting OAuth authorization to read and send emails. Once granted, a `token.json` file is cached inside the `credentials` folder for all future operations).*

## 10. Future Scope
- **Automatic Polling Daemon**: Run as an asynchronous service that processes emails immediately on receipt rather than pulling on demand.
- **Evaluative Fine-Tuning**: Hook into historical ticketing databases (e.g., Salesforce, Zendesk) to train reply patterns matching specific company brand voices.
- **RAG (Retrieval-Augmented Generation)**: Connect Gemini to internal company knowledge bases to draft replies citing specific return policies and products.
