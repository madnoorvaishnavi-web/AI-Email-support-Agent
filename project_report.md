# Project Report: AI-Powered Email Support Agent

**Subject / Domain**: Customer Support Automation, Natural Language Processing, Generative AI  
**Academic Project Reference**: Final Year Academic Capstone Project  

---

## 1. Introduction
Customer support operations are vital to maintaining customer satisfaction and brand reputation. With the exponential growth of e-commerce, software services, and online platforms, the sheer volume of support tickets sent via email has grown dramatically. This project designs and implements an **AI-Powered Email Support Agent** using Python. The application integrates the **Google Gmail API** and the state-of-the-art **Google Gemini 1.5 Flash Large Language Model** to establish an automated support pipeline. The agent checks a support inbox, detects incoming questions, classifies the issues, assigns priority levels, drafts high-quality professional responses, and provides an interactive web dashboard for human validation and email dispatch.

## 2. Existing System
In standard corporate support models, email triage is done manually. The workflow consists of the following steps:
1. Support agents log into a shared email inbox.
2. They scan headers and read each body content to determine what the customer is asking.
3. They manually flag emails for priority (e.g., placing payments or refund queries in high priority).
4. They copy-paste response templates, modify placeholders, and dispatch replies.

### Disadvantages of the Existing System:
- **High Response Latency**: Customers can wait hours or days for simple requests.
- **Human Triage Inconsistencies**: Different agents might assign different priorities or categorize identical problems differently.
- **Resource Inefficiency**: Employs human hours on repetitive answers instead of complex, specialized edge cases.
- **Scalability Barriers**: Incoming ticket rushes during sales, holidays, or system outages completely overwhelm manual triage lines.

## 3. Proposed System
The proposed system automates email triage and response generation while retaining human-in-the-loop oversight. The system connects directly to Gmail via the Gmail API, parses the email body, and feeds it into the Gemini LLM. The AI engine classifies the category and urgency, and drafts a custom contextual response. Support staff interact with a clean Streamlit dashboard that keeps track of the state, review the draft, and dispatch the email with a single click.

### Advantages of the Proposed System:
- **Rapid Response Generation**: Pre-analyzes and drafts replies in seconds.
- **Standardized Classification**: LLMs classify queries consistently based on predefined criteria.
- **Optimized Prioritization**: Highlights high-priority tickets automatically to prevent SLA breaches.
- **Human-in-the-Loop Control**: Reduces risk by allowing support staff to review and edit AI outputs before they are sent.
- **Secure Credentials Caching**: Uses localized, tokenized authentication parameters (OAuth 2.0).

## 4. Modules
The software consists of three core architectural modules:
1.  **Gmail Integration Module (`gmail/`)**:
    *   `read_email.py`: Checks for unread inbox messages, retrieves MIME message payloads, extracts headers (From, Subject, Date), and handles HTML parsing.
    *   `send_email.py`: Constructs a MIME Text structure, encodes it using URL-safe base64, and dispatches the raw message via the Gmail API.
2.  **AI Orchestration Module (`gemini_reply.py`)**:
    *   Loads API keys from environment settings.
    *   Builds prompt templates and requests JSON-based completions.
    *   Validates keys and implements error fallback handling.
3.  **Operations Dashboard Module (`dashboard/app.py`)**:
    *   Framer built on Streamlit that maintains user states across page refreshes.
    *   Manages "Pending" and "Replied" records.

## 5. AI Classification
Categorization is performed using zero-shot classification via the Gemini API. The prompt establishes constraints forcing the model to select exactly one of five standardized categories:
-   `PAYMENT ISSUE` (e.g., billing failures, double charges)
-   `ORDER ISSUE` (e.g., shipment delays, incorrect items)
-   `REFUND ISSUE` (e.g., request for money back, return status)
-   `ACCOUNT ISSUE` (e.g., login problems, password reset issues)
-   `GENERAL QUERY` (e.g., store hours, general product catalog questions)

The API is configured with `response_mime_type="application/json"` to ensure the model responds with structured JSON that can be reliably mapped to the UI.

## 6. Priority Detection
Urgency classification is critical for triaging. The system automatically reads the language sentiment, frustration indicators, and content keywords to determine urgency:
-   **HIGH**: Assigned to financial issues (payment, billing errors) or highly frustrated, time-sensitive inquiries.
-   **MEDIUM**: Assigned to order delays, account access difficulties, or active purchase queries.
-   **LOW**: Assigned to generic inquiries, suggestions, or general feedback.

By highlighting these priorities in yellow, support agents can address high-priority tickets first.

## 7. Reply Generation
Unlike simple canned responses, the reply generator creates context-specific drafts. The model is prompted to:
-   Adopt a polite, professional, and helpful customer support persona.
-   Address the customer's specific problem description directly.
-   Provide actionable resolution steps or request necessary details (e.g., asking for an invoice number for a refund issue).
-   Conclude with a professional closing signature.

The draft is returned in the `reply` property of the JSON structure, ready for user review.

## 8. Dashboard
The dashboard, implemented in `dashboard/app.py` using Streamlit, serves as the control center:
*   **State Persistence**: Uses Streamlit `session_state` to store generated replies and email status (Pending vs. Replied). This solves the classic Streamlit bug where button reruns erase generated text.
*   **Status Indicator**: Renders visual cues (Yellow warning badge for "Pending" and Green success badge for "Replied") showing the live status of the email ticket.
*   **Data Columns**: Neatly displays the Sender, Subject, Status, parsed Customer Message, Category, Priority, and AI Generated Reply.
*   **Execution Controls**: A "Generate AI Reply" button initiates classification, and a "Send Reply" button dispatches the drafted response via Gmail.

## 9. Conclusion
The **AI-Powered Email Support Agent** demonstrates the practical application of Large Language Models in corporate workflows. By combining the security of the Gmail API, the generative capability of Google Gemini, and the simplicity of Streamlit, the project successfully automates email triage and drafting. This hybrid approach significantly increases operational efficiency, guarantees standard SLA compliance through automatic priority detection, and maintains high communication quality via human-in-the-loop review.
