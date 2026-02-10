BFHL REST API — Bajaj Backend Assessment
👤 Author

Name: Samundra Poudel
Email: samundra1614.be23@chitkarauniversity.edu.in

📌 Project Overview

This project implements two REST APIs as part of the Bajaj backend assessment.

The APIs are designed with production-oriented principles including:

Strict response structure

Input validation

Correct HTTP status codes

Graceful error handling

External AI integration (with fallback safety)

🛠 Tech Stack

Python

FastAPI

Uvicorn

Requests

Google Gemini API (with fallback safety)

Render (Cloud Deployment)

🌐 Live API

Base URL:

https://bajaj-health-gcn2.onrender.com

📡 API Endpoints
✅ GET /health

Health check endpoint.

Sample Response
{
  "is_success": true,
  "official_email": "samundra1614.be23@chitkarauniversity.edu.in"
}

✅ POST /bfhl

Processes one of the following operations:

Key	Input	Output
fibonacci	Integer	Fibonacci series
prime	Integer Array	Prime numbers
lcm	Integer Array	LCM value
hcf	Integer Array	HCF value
AI	String	One-word AI response
📥 Request Examples
Fibonacci
POST /bfhl

{
  "fibonacci": 7
}

Prime Numbers
{
  "prime": [2,4,7,9,11]
}

LCM
{
  "lcm": [12,18,24]
}

HCF
{
  "hcf": [24,36,60]
}

AI Query
{
  "AI": "Capital of Maharashtra"
}

🧪 Testing The API
Using cURL
curl -X POST https://bajaj-health-gcn2.onrender.com/bfhl \
-H "Content-Type: application/json" \
-d '{"fibonacci":7}'

Using Postman

Method: POST
Endpoint: /bfhl
Body Type: Raw JSON

🛡 Error Handling

The API ensures:

Invalid input → HTTP 400

Server failure → HTTP 500

AI provider failure → Safe fallback response

Consistent response structure across all endpoints

🔐 Security Practices

API keys stored using environment variables

.env excluded using .gitignore

No hardcoded secrets in repository

📦 Local Setup
Clone Repository
git clone <your-repo-url>
cd project

Install Dependencies
pip install -r requirements.txt

Run Locally
uvicorn main:app --reload

☁ Deployment

This project is deployed using Render Cloud Platform.

✅ Evaluation Readiness

✔ Public GitHub repository
✔ Public deployed API
✔ Required endpoints implemented
✔ Strict response structure followed
✔ Input validation implemented
✔ Error handling implemented
✔ AI integration included with fallback safety

📞 Contact

For any queries related to this submission:

Email: samundra1614.be23@chitkarauniversity.edu.in