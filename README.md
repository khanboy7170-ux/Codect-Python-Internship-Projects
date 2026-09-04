# Python Development & AI Internship Projects 🚀

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask&logoColor=white)
![AICTE](https://img.shields.io/badge/AICTE%20%26%20ICAC-Approved-brightgreen?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

A comprehensive repository containing backend microservices, REST APIs, and automated conversational modules developed during the 1-Month Internship at **Codec Technologies Pvt. Ltd.** under the **National Internship Portal (Ministry of Education / AICTE)**.

---

## 📌 Featured Modules

### 1. Secure JWT Authentication REST API
* **Architecture:** Flask-based RESTful API with token-based access control.
* **Security:** Password hashing, encrypted payload tokens using JSON Web Tokens (JWT), and route-protection middleware.
* **Endpoints:** User Registration (`/api/register`), User Login (`/api/login`), and Protected Resource Access (`/api/dashboard`).

### 2. Intelligent Customer Support Assistant
* **Logic:** Lightweight, rule-based conversational flow engine.
* **Functionality:** Dispatches contextual responses, routes technical support queries, and handles user queries with structured fallback handling.
* **Integration:** Seamlessly hooked to a Flask server returning JSON payloads for quick frontend rendering.

### 3. Utility & Automation Workflows
* Modular Python scripts designed for payload validation, data sanitation, and automated formatting.

---

## 📂 Project Structure

```text
├── auth-service/
│   ├── app.py              # Main Flask application & routes
│   ├── auth_middleware.py  # JWT decoding and route decorator
│   └── models.py           # In-memory / DB schema logic
├── ai-support-bot/
│   ├── chatbot.py          # Rule-based query router & matching engine
│   ├── intents.json        # Intent mapping and canned responses
│   └── bot_routes.py       # API endpoints for query submission
├── requirements.txt        # Project dependencies
└── README.md               # Repository documentation
