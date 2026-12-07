# 🚀 ResumeRadar AI
### AI-Powered Resume Analyzer & Smart Job Matching Platform

<p align="center">
  <b>Upload Your Resume. Discover Your Next Opportunity.</b>
</p>

<p align="center">
  <a href="https://resumesradar.streamlit.app/">
    🌐 **Try Live Demo**
  </a>
</p>

---

## 🌐 Live Demo

**Try ResumeRadar AI here:**

👉 https://resumesradar.streamlit.app/

No local installation is required to explore the deployed application.

---

## 📌 About the Project

ResumeRadar AI is an AI-powered job discovery and resume matching platform developed using **Python, Streamlit, and Google Gemini API**.

Finding relevant job opportunities can be time-consuming. Job seekers often search across multiple platforms, manually compare job descriptions with their skills, and struggle to identify suitable opportunities.

ResumeRadar AI aims to simplify this process by combining resume analysis, skill extraction, automated job searching, and job matching in one application.

Users can either upload their resume or directly enter job search keywords. The application analyzes the available information, searches for relevant opportunities through integrated job APIs, and displays matching job listings.

### 🎯 Problem It Solves

- Manual job searching takes time.
- Candidates struggle to identify jobs matching their skills.
- Searching across multiple job platforms can be inconvenient.
- Candidates may overlook relevant opportunities.
- Comparing resume skills with job requirements manually is difficult.

### 💡 Our Solution

ResumeRadar AI provides a centralized interface where users can analyze their resume, discover relevant jobs, and prioritize opportunities according to their skill profiles.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| Resume Upload | Upload PDF, DOCX, or TXT resumes |
| AI Resume Analysis | Analyze resume content using Gemini API |
| Skill Extraction | Identify technical skills and relevant keywords |
| Keyword-Based Search | Search jobs without uploading a resume |
| Smart Job Matching | Compare job requirements with candidate skills |
| Multiple Job APIs | Collect opportunities from integrated job providers |
| Parallel API Fetching | Fetch job data concurrently to improve response time |
| Duplicate Removal | Remove repeated job listings |
| Match Score | Calculate job relevance based on available profile information |
| Job Recommendations | Display relevant job opportunities |
| Direct Apply Links | Navigate to original job application pages |
| Export Results | Download job search results in JSON format |

---

## ⚙️ How ResumeRadar AI Works

The application follows a simple workflow:

### Step 1: Choose Your Search Method

Users can choose either of the following methods:

**Method A — Resume-Based Job Search**

- Upload a resume in PDF, DOCX, or TXT format.
- The application extracts the resume text.
- Gemini API analyzes the resume and identifies relevant skills.
- Search keywords are generated using the extracted profile.

**Method B — Keyword-Based Job Search**

- Enter a job title, technology, or skill.
- Add a preferred location.
- Search directly without uploading a resume.

### Step 2: Resume Processing

The application extracts text from the uploaded document using Python libraries:

- PyPDF — PDF text extraction.
- python-docx — DOCX text extraction.
- Python file handling — TXT processing.

The extracted content is prepared for further analysis.

### Step 3: AI-Powered Resume Analysis

Google Gemini API processes the extracted resume information.

It helps identify:

- Technical skills
- Relevant technologies
- Education information
- Experience-related information
- Professional keywords
- Suitable job-search terms

### Step 4: Generate Search Keywords

Based on the extracted resume profile, the application generates relevant job-search queries.

For example:

**Resume skills:**
- Python
- Django
- FastAPI
- PostgreSQL
- REST API

**Possible search keywords:**
- Python Developer
- Django Developer
- Backend Developer
- Python API Developer

### Step 5: Fetch Jobs from Multiple APIs

ResumeRadar AI integrates multiple job providers:

- Jobvetta API
- Jooble API
- eGig API

The application sends requests to configured providers concurrently using Python's `ThreadPoolExecutor`.

This reduces the need to wait for each API request sequentially.

### Step 6: Process and Match Job Results

After receiving job listings, the application:

1. Normalizes job information into a common structure.
2. Removes duplicate listings.
3. Extracts relevant job information.
4. Compares job requirements with available resume skills.
5. Calculates a job relevance score.
6. Organizes the matching opportunities.

### Step 7: Display Job Recommendations

Users can explore the available results, review job descriptions, check locations, and open original application links.

---

## 🔄 Application Architecture

```text
             USER
               |
       +-------+--------+
       |                |
  Upload Resume     Enter Keywords
       |                |
  Extract Text      Search Query
       |                |
  Gemini API             |
       |                |
  Resume Analysis        |
       |                |
  Extract Skills         |
       |                |
  Generate Queries      |
       |                |
       +-------+--------+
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
        Remove Duplicates
               |
         Job Matching
               |
        Calculate Score
               |
       Streamlit Dashboard
               |
       Job Recommendations
               |
         Apply / Export
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered resume analysis |
| Requests | External API communication |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| python-dotenv | Environment variable management |
| Concurrent Futures | Parallel job API requests |
| JSON | Structured data handling |
| Regular Expressions | Text processing and keyword extraction |

---

## 🔌 API Integrations

### Google Gemini API

Used for:
- Resume analysis
- Skill identification
- Structured profile generation
- Job-search keyword generation

### Jobvetta API

Used to retrieve job opportunities based on configured search keywords and location.

### Jooble API

Used to search and retrieve job listings from the Jooble job search service.

### eGig API

Used as an additional job data source.

**Note:** API availability, quotas, and response formats depend on the respective providers.

---

## ⚡ Performance Optimization

Performance is an important part of ResumeRadar AI.

The application uses:

- Concurrent API requests with `ThreadPoolExecutor`.
- Configurable worker limits.
- Limited search queries to avoid unnecessary requests.
- Job result limits to control response size.
- Duplicate removal to avoid repeated listings.
- Request timeouts and error handling.
- Fallback mechanisms for situations where AI analysis is unavailable.

These techniques help improve the application's responsiveness and reliability.

---

## 💻 Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ResumeRadar-AI.git
```

### 2. Navigate to the Project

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

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key

JOBVETTA_API_KEY=your_jobvetta_api_key

JOOBLE_API_KEY=your_jooble_api_key
```

Add any additional credentials required by your configured APIs.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🔐 Environment & API Security

- Store API keys in `.env` during local development.
- Never hardcode secret credentials in application code.
- Add `.env` to `.gitignore`.
- Configure Streamlit Secrets when deploying.
- Never upload API credentials to a public GitHub repository.
- Rotate credentials immediately if they are accidentally exposed.

---

# 🎤 Interview Questions and Answers

The following questions explain the technical concepts used in ResumeRadar AI and help prepare for a project-based technical interview.

## 1. Project Overview

### Q1. What is ResumeRadar AI?

**Answer:**

ResumeRadar AI is an AI-powered resume analysis and job matching application built using Python and Streamlit. It allows users to upload their resumes or search using keywords. The application analyzes resume skills, fetches jobs from multiple APIs, and recommends relevant opportunities based on profile information.

### Q2. Why did you develop this project?

**Answer:**

I developed this project to solve the problem of manual job searching. Candidates often spend considerable time searching different platforms and comparing job descriptions with their skills. ResumeRadar AI automates parts of this process and helps users discover relevant job opportunities in one place.

### Q3. What are the main features of your project?

**Answer:**

The main features include resume upload, AI-powered resume analysis, skill extraction, keyword-based job search, multiple API integrations, parallel job fetching, duplicate removal, job matching, and downloadable results.

### Q4. What was your role in developing this project?

**Answer:**

I worked on the application development, including the Streamlit interface, resume text extraction, Gemini API integration, external job API integration, parallel processing, job data normalization, matching logic, and deployment.

## 2. Python and Streamlit

### Q5. Why did you choose Python?

**Answer:**

I chose Python because it provides libraries for document processing, API integration, text analysis, automation, and AI development. Its simple syntax also makes it suitable for rapid application development.

### Q6. Why did you use Streamlit?

**Answer:**

Streamlit allows developers to build interactive web applications directly using Python without requiring separate frontend development. It provides components such as file uploaders, buttons, text inputs, tables, and download buttons.

### Q7. What is `st.file_uploader()`?

**Answer:**

`st.file_uploader()` is a Streamlit function that allows users to upload files through the application interface.

Example:

```python
uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "docx", "txt"]
)
```

### Q8. What is the purpose of `st.session_state`?

**Answer:**

`st.session_state` stores information across Streamlit reruns during a user's session. It helps preserve search results, user inputs, and other application data.

## 3. Resume Processing and Gemini API

### Q9. How does your application extract text from PDF files?

**Answer:**

The application uses the PyPDF library. It reads the uploaded PDF and extracts text from individual pages.

Example:

```python
from pypdf import PdfReader

reader = PdfReader(uploaded_file)

resume_text = "\n".join(
    page.extract_text() or ""
    for page in reader.pages
)
```

### Q10. How do you process DOCX files?

**Answer:**

I use the `python-docx` library to read paragraphs from uploaded Word documents and combine their text for further processing.

### Q11. What is Google Gemini API?

**Answer:**

Google Gemini API provides access to Google's generative AI models. In this project, it is used to analyze resume content and generate structured information such as skills and relevant job-search keywords.

### Q12. How do you integrate Gemini API with Python?

**Answer:**

I use the Google Gen AI Python SDK. The application initializes the client using an API key and sends a prompt containing the extracted resume information to the selected Gemini model.

Example:

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Analyze this resume: ..."
)

print(response.text)
```

In the deployed application, API credentials should be loaded from Streamlit Secrets rather than hardcoded.

### Q13. What happens if Gemini API fails?

**Answer:**

Gemini API requests can fail because of quota limits, temporary server errors, or network issues. The application uses error handling and fallback logic where available so that basic keyword-based processing can continue without successful AI analysis.

## 4. API Integration and Parallel Processing

### Q14. What is an API?

**Answer:**

An API, or Application Programming Interface, allows two software systems to communicate with each other. ResumeRadar AI uses external job APIs to retrieve job listings.

### Q15. Why did you integrate multiple job APIs?

**Answer:**

I integrated multiple providers to collect job listings from different sources. This can increase the variety of available opportunities and reduce dependence on a single provider.

### Q16. What is the difference between GET and POST requests?

**Answer:**

- GET is commonly used to retrieve information from a server.
- POST is commonly used to send data to a server for processing or resource creation.

In my application, the request method depends on the requirements of each job API.

### Q17. What is `ThreadPoolExecutor`?

**Answer:**

`ThreadPoolExecutor` is a Python concurrency utility that executes multiple tasks using a pool of threads. I use it to send requests to different job APIs concurrently instead of waiting for each request to finish sequentially.

Example:

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(
        executor.map(fetch_jobs, api_urls)
    )
```

### Q18. Why is parallel processing useful in this project?

**Answer:**

When multiple APIs are called sequentially, the application waits for each request one by one. Parallel execution allows independent API requests to run concurrently, which can reduce total waiting time.

### Q19. How do you handle duplicate job listings?

**Answer:**

The application normalizes job data and checks unique identifiers or combinations of relevant fields, such as job title, company, and location, to identify duplicate listings.

### Q20. How do you handle API errors?

**Answer:**

I use exception handling, request timeouts, and provider-specific error handling. If one API fails, the application can continue processing successful responses from other providers instead of failing the entire search.

## 5. Job Matching and Deployment

### Q21. How does your job matching system work?

**Answer:**

The application compares extracted resume skills and keywords with the available job information. It calculates a relevance score using the matching logic implemented in the application. This helps users prioritize jobs that appear more relevant to their profiles.

### Q22. Is your job match score a machine learning prediction?

**Answer:**

The score is based on the matching logic implemented in the application. Gemini is used for AI-based resume analysis, but the match score should not be described as a trained machine learning prediction unless a trained model is actually implemented.

### Q23. How did you deploy this project?

**Answer:**

I deployed the application using Streamlit Community Cloud. The source code is maintained in GitHub, and API credentials are configured through Streamlit Secrets.

### Q24. How do you secure API keys?

**Answer:**

I use environment variables through `.env` for local development and Streamlit Secrets for deployment. I avoid storing credentials directly in source code or committing them to GitHub.

### Q25. What challenges did you face while developing this project?

**Answer:**

Some major challenges included:
- Gemini API quota and temporary server errors.
- Different response structures from multiple job APIs.
- Reducing job-fetching time.
- Handling duplicate job listings.
- Extracting text from different resume formats.
- Managing missing or invalid API responses.

I addressed these issues using error handling, parallel execution, data normalization, and fallback processing.

### Q26. What improvements would you like to make in the future?

**Answer:**

I would like to add semantic job matching, advanced filters, saved jobs, application tracking, salary-based filtering, improved resume feedback, and additional job provider integrations.

---

## 🚀 Future Enhancements

- Semantic resume-to-job matching.
- Advanced job filtering by salary, experience, and location.
- Personalized job recommendations.
- Saved jobs and application tracking.
- Resume improvement suggestions.
- Additional job API integrations.
- Job alerts and notifications.
- Improved AI response caching and performance.

---

## ⚠️ Limitations

- Job availability depends on external API providers.
- API quotas and network issues can affect search results.
- Resume extraction may not work perfectly with scanned or image-based PDFs.
- AI-generated resume analysis may occasionally contain inaccurate information.
- Match scores are estimates based on implemented matching logic, not guarantees of selection or employment.
- Some job listings may be outdated or duplicated despite filtering.

---

## 👨‍💻 Author

**Vinay Maurya**

GitHub: [@vinne01](https://github.com/vinne01)

---

## 🌐 Try ResumeRadar AI

**Ready to discover relevant job opportunities?**

👉 **Live Application:** https://resumesradar.streamlit.app/

---

<p align="center">
  <b>ResumeRadar AI</b><br>
  Upload Your Resume. Discover Your Next Opportunity.
</p>
