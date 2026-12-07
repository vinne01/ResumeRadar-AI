# <p align="center">🚀 ResumeRadar AI</p>

<h3 align="center">AI-Powered Resume Analyzer & Smart Job Matching Platform</h3>

<p align="center">
  <b>Upload Your Resume. Discover Your Next Opportunity.</b>
</p>

<p align="center">
  <a href="https://resumesradar.streamlit.app/">
    <strong>🌐 LIVE DEMO — TRY RESUMERADAR AI</strong>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Google-Gemini%20API-8E75B2?logo=googlegemini" alt="Gemini">
  <img src="https://img.shields.io/badge/Job%20Search-Multi--API-success" alt="Multi API">
  <img src="https://img.shields.io/badge/Status-Live-brightgreen" alt="Live">
</p>

---

## 🌐 Live Application

**Try the application:** https://resumesradar.streamlit.app/

Explore the application directly in your browser without installing anything locally.

---

## 📖 About ResumeRadar AI

ResumeRadar AI is an intelligent job discovery and resume matching platform developed using **Python, Streamlit, and Google Gemini API**.

Finding the right job is not always easy. Candidates often spend hours searching different job portals, reviewing job descriptions, and comparing their skills with employer requirements.

ResumeRadar AI simplifies this process by combining AI-powered resume analysis and automated job discovery into a single platform.

Users can either upload their resumes or enter job-search keywords manually. The application extracts relevant skills, generates search queries, fetches opportunities from multiple job APIs, and calculates job relevance scores.

**The main objective is to help job seekers discover opportunities that align with their skills and career interests while reducing manual searching.**

## ✨ Key Features

| Feature | Description |
|---|---|
| 📄 Resume Upload | Upload resumes in PDF, DOCX, and TXT formats |
| 🤖 AI Resume Analysis | Analyze resume content using Google Gemini API |
| 🧠 Skill Extraction | Identify technical skills and relevant keywords |
| 🔍 Keyword-Based Search | Search directly without uploading a resume |
| 🎯 Smart Job Matching | Compare resume skills with job requirements |
| 🔗 Multiple Job APIs | Retrieve opportunities from different job providers |
| ⚡ Parallel Fetching | Fetch job data concurrently using Python threads |
| ♻️ Duplicate Removal | Remove repeated job listings |
| 📊 Match Score | Calculate job relevance based on matching logic |
| 💼 Job Recommendations | Display relevant job opportunities |
| 🔗 Direct Apply Links | Access original job application pages |
| 📥 Export Results | Download job search results in JSON format |
| 🛡️ Fallback Mechanism | Continue basic keyword-based search when Gemini analysis fails |

---

## ⚙️ How It Works

ResumeRadar AI supports two job-search methods.

### Method 1: Resume-Based Job Search

1. Upload your resume in PDF, DOCX, or TXT format.
2. The application extracts text from the uploaded document.
3. Gemini API analyzes the extracted resume content.
4. Relevant skills, technologies, and experience-related information are identified.
5. Search keywords are generated from the extracted profile.
6. Multiple job APIs fetch relevant opportunities.
7. Jobs are processed, deduplicated, and matched against available resume skills.
8. Relevant job recommendations are displayed.

### Method 2: Keyword-Based Job Search

1. Enter a job title, skill, or technology.
2. Select your preferred job location.
3. Start the job search without uploading a resume.
4. The application fetches matching opportunities through configured job APIs.
5. Review the available job listings and application links.

---

## 🔄 System Architecture

```text
                    USER
                      |
             +--------+--------+
             |                 |
        Upload Resume      Enter Keywords
             |                 |
        Extract Text       Search Query
             |
        Gemini API
             |
       Resume Analysis
             |
       Extract Skills
             |
      Generate Keywords
             |
             +---------+
                       |
                Job Search Engine
                       |
              +--------+--------+
              |        |        |
           Jobvetta  Jooble   eGig
              |        |        |
              +--------+--------+
                       |
                Parallel Fetching
                       |
                Data Normalization
                       |
                 Deduplication
                       |
                  Job Matching
                       |
                 Match Scoring
                       |
               Streamlit Dashboard
                       |
              Job Recommendations
                       |
                 Apply / Export
```

---

## 🛠️ Technology Stack

| Technology | Implementation |
|---|---|
| Python | Core application logic |
| Streamlit | Frontend and interactive dashboard |
| Google Gemini API | AI-powered resume analysis |
| Requests | HTTP requests and API integration |
| PyPDF | PDF resume text extraction |
| python-docx | DOCX document processing |
| python-dotenv | Environment variable management |
| Concurrent Futures | Parallel API execution |
| JSON | Structured data processing |
| Regular Expressions | Text processing and keyword extraction |

---

## 🔌 External API Integrations

### Google Gemini API
Used for intelligent resume analysis, skill identification, and job-search keyword generation.

### Jobvetta API
Used to retrieve job opportunities based on search keywords and location.

### Jooble API
Provides additional job listings through its job-search API.

### eGig API
Integrated as another source of job opportunities.

*Note: API availability, quotas, and response formats depend on the respective service providers.*

---

## ⚡ Performance & Reliability

ResumeRadar AI uses several techniques to improve search performance and handle API failures.

- **Parallel API Requests:** Uses `ThreadPoolExecutor` to execute independent job API requests concurrently.
- **Search Optimization:** Limits unnecessary search queries and job results.
- **Data Normalization:** Converts different API response formats into a consistent structure.
- **Duplicate Detection:** Removes repeated job listings.
- **Error Handling:** Handles API failures and network exceptions.
- **AI Fallback:** Uses Python-based skill extraction and keyword generation when Gemini analysis is unavailable.
- **Request Timeouts:** Prevents requests from waiting indefinitely.

---

## 💻 Installation & Setup

Follow these steps to run ResumeRadar AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ResumeRadar-AI.git
```

### 2. Open the Project Directory

```bash
cd ResumeRadar-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Credentials

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
JOBVETTA_API_KEY=your_jobvetta_api_key
JOOBLE_API_KEY=your_jooble_api_key
```

Add any additional credentials required by your configured job providers.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your default browser.

---

## 🔐 Security & Configuration

- Store API keys in `.env` during local development.
- Use Streamlit Secrets for deployed applications.
- Never hardcode API credentials in public source code.
- Add `.env` to `.gitignore`.
- Never commit secret credentials to GitHub.
- Rotate API keys if they are accidentally exposed.

---

# 🎤 Project Interview Questions & Answers

These questions cover the architecture, Python concepts, AI integration, API handling, and implementation decisions behind ResumeRadar AI.

### 1. What is ResumeRadar AI?

ResumeRadar AI is an AI-powered job discovery and resume matching platform built using Python and Streamlit. It analyzes resumes, extracts skills, searches multiple job APIs, and recommends relevant opportunities based on the candidate's profile.

### 2. What problem does this project solve?

It reduces the effort required to search for relevant jobs manually. Instead of visiting multiple platforms and comparing job descriptions individually, users can upload their resumes or enter keywords and discover opportunities through one application.

### 3. Why did you choose Python?

Python provides a rich ecosystem for AI integration, document processing, API communication, automation, and data manipulation. It allowed me to develop the complete application efficiently.

### 4. Why did you use Streamlit?

Streamlit makes it possible to build interactive web applications using Python without developing a separate frontend using HTML, CSS, and JavaScript.

### 5. How does resume text extraction work?

The application uses PyPDF for PDF documents, python-docx for Word documents, and standard Python file handling for text files.

### 6. Why did you integrate Gemini API?

Gemini API helps analyze resume content and extract structured information such as technical skills, technologies, and relevant job-search keywords.

### 7. What happens if Gemini API fails?

The application uses exception handling and a Python-based fallback mechanism. It can extract recognizable skills using predefined patterns and generate search keywords so that basic job searching can continue.

### 8. How does keyword generation work?

The application identifies relevant skills and combines them into job-role-based search queries. For example, Python, Django, and PostgreSQL can be used to generate queries such as Python Developer and Django Developer.

### 9. Why did you integrate multiple job APIs?

Different providers may return different job opportunities. Integrating multiple sources helps increase job coverage and reduces dependency on a single provider.

### 10. What is an API?

An API (Application Programming Interface) allows different software applications to communicate and exchange information. My application uses external APIs to retrieve job listings.

### 11. What is the difference between GET and POST?

GET requests are generally used to retrieve information from a server, while POST requests send information to a server for processing. The application uses the request method required by each provider.

### 12. What is ThreadPoolExecutor?

`ThreadPoolExecutor` is a Python utility from the `concurrent.futures` module. It allows multiple independent tasks to execute concurrently using a pool of threads.

### 13. Why did you use parallel processing?

Job APIs involve network requests, and waiting for each request sequentially can increase response time. Parallel processing allows multiple independent requests to run concurrently, reducing overall waiting time.

### 14. How do you handle duplicate jobs?

The application normalizes job data and checks identifiers or combinations of fields such as job title, company, and location to identify repeated listings.

### 15. How does the job matching system work?

The application compares extracted resume skills and keywords with available job information. Its matching logic calculates a relevance score to help users prioritize opportunities.

### 16. Is your matching score generated by a trained machine learning model?

No. The current matching score is calculated using the application's implemented matching logic. Gemini is used for resume analysis, but the score should not be presented as a trained ML prediction.

### 17. How do you handle API errors?

I use request timeouts, exception handling, and provider-specific error handling. If one provider fails, successful results from other providers can still be processed.

### 18. How do you manage API keys?

I use environment variables through `.env` during local development and Streamlit Secrets in deployment. This prevents sensitive credentials from being exposed in the source code.

### 19. How did you deploy the application?

I deployed ResumeRadar AI using Streamlit Community Cloud. The source code is maintained in GitHub, and deployment credentials are configured through Streamlit Secrets.

### 20. What were the major development challenges?

Some challenges included Gemini API quota errors, different API response structures, slow job fetching, duplicate listings, and resume text extraction. I addressed these using fallback mechanisms, parallel requests, data normalization, and error handling.

### 21. What improvements would you add in the future?

I would like to implement semantic resume-to-job matching, advanced job filters, saved jobs, application tracking, personalized recommendations, and additional job API integrations.

---

## 🚀 Future Enhancements

- Semantic matching using embeddings.
- Advanced filters for salary, location, and experience.
- Personalized job recommendations.
- Save and bookmark job opportunities.
- Job application tracking dashboard.
- AI-powered resume improvement suggestions.
- Additional job provider integrations.
- Job alerts and notifications.

---

## ⚠️ Limitations

- Job availability depends on external API providers.
- API quotas and network issues can affect results.
- Scanned PDFs may require OCR for text extraction.
- AI-generated resume analysis may occasionally contain inaccuracies.
- Match scores are estimates and do not guarantee job selection.
- Some external job listings may be outdated or duplicated.

---

## 👨‍💻 Developed By

**Vinay Maurya**

- GitHub: [@vinne01](https://github.com/vinne01)

---

<p align="center">
  <h3 align="center">🚀 ResumeRadar AI</h3>
  <p align="center">
    Upload Your Resume. Discover Your Next Opportunity.
  </p>
  <p align="center">
    <a href="https://resumesradar.streamlit.app/">
      <strong>Explore Live Application →</strong>
    </a>
  </p>
</p>
