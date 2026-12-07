
import os
import re
import io
import json
import time
import random
import logging
import requests
import streamlit as st

from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pypdf import PdfReader
from docx import Document
from google import genai


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ResumeRadar AI",
    page_icon="💼",
    layout="wide"
)

load_dotenv()
logging.basicConfig(level=logging.ERROR)

MAX_JOBS = 30
TIMEOUT = (5, 12)


# =====================================================
# API CONFIGURATION
# =====================================================

def get_secret(key, default=""):
    try:
        value = st.secrets.get(key, "")
    except Exception:
        value = ""

    return str(value or os.getenv(key, default)).strip()


GEMINI_API_KEY = get_secret("GEMINI_API_KEY")
JOBVETTA_API_KEY = get_secret("JOBVETTA_API_KEY")
JOOBLE_API_KEY = get_secret("JOOBLE_API_KEY")

MODEL_NAME = get_secret(
    "MODEL_NAME",
    "gemini-2.5-flash"
)


@st.cache_resource
def get_gemini_client(api_key):
    if not api_key:
        return None

    return genai.Client(api_key=api_key)


GEMINI_CLIENT = get_gemini_client(GEMINI_API_KEY)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 800;
    text-align: center;
    color: #2563eb;
}
.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="main-title">💼 ResumeRadar AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload Your Resume. Discover Your Next Opportunity</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================================
# RESUME TEXT EXTRACTION
# =====================================================

def extract_resume_text(uploaded_file):

    filename = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    try:
        if filename.endswith(".pdf"):
            reader = PdfReader(io.BytesIO(file_bytes))

            return "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif filename.endswith(".docx"):
            document = Document(io.BytesIO(file_bytes))

            return "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        elif filename.endswith(".txt"):
            return file_bytes.decode(
                "utf-8",
                errors="ignore"
            )

    except Exception as error:
        logging.error("Resume extraction error: %s", error)

    return ""


# =====================================================
# GEMINI API WITH RETRY
# =====================================================

def gemini_generate(prompt):

    if not GEMINI_CLIENT:
        raise RuntimeError("Gemini API key is missing.")

    for attempt in range(3):

        try:
            response = GEMINI_CLIENT.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text.strip()

        except Exception as error:

            error_text = str(error).lower()

            retryable = any(
                term in error_text
                for term in [
                    "503",
                    "unavailable",
                    "500",
                    "502",
                    "504",
                    "timeout",
                    "temporarily",
                    "429",
                    "resource_exhausted"
                ]
            )

            if retryable and attempt < 2:
                time.sleep(
                    (2 ** attempt) + random.uniform(0, 0.5)
                )
                continue

            raise RuntimeError(
                f"Gemini request failed: {error}"
            ) from error


# =====================================================
# GEMINI RESUME ANALYSIS
# =====================================================

def analyze_resume(resume_text):

    prompt = f"""
Analyze the following resume.

Return ONLY valid JSON in this format:

{{
    "summary": "Short professional summary",
    "skills": ["Python", "Django", "SQL"],
    "search_query": "Python Django Developer"
}}

Rules:
- Extract only skills actually mentioned in the resume.
- Do not invent qualifications or experience.
- Generate a short relevant job search query.
- Return valid JSON only.

RESUME:
{resume_text[:10000]}
"""

    raw = gemini_generate(prompt)

    raw = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        raw.strip(),
        flags=re.IGNORECASE
    )

    result = json.loads(raw)

    if not isinstance(result, dict):
        raise ValueError("Invalid Gemini response.")

    skills = result.get("skills", [])

    if not isinstance(skills, list):
        skills = []

    return {
        "summary": str(result.get("summary", "")),
        "skills": [
            str(skill).strip()
            for skill in skills
            if str(skill).strip()
        ],
        "search_query": str(result.get("search_query", "")).strip()
    }


# =====================================================
# PYTHON-BASED SKILL EXTRACTION
# FALLBACK WHEN GEMINI FAILS
# =====================================================

SKILL_DATABASE = {

    "Python": [
        "python", "python programming", "python developer"
    ],

    "Django": [
        "django", "django rest framework", "drf"
    ],

    "FastAPI": [
        "fastapi", "fast api"
    ],

    "Flask": [
        "flask"
    ],

    "Java": [
        "java", "core java"
    ],

    "JavaScript": [
        "javascript", "js", "ecmascript"
    ],

    "React": [
        "react", "react.js", "reactjs"
    ],

    "Node.js": [
        "node.js", "nodejs", "node js"
    ],

    "HTML": [
        "html", "html5"
    ],

    "CSS": [
        "css", "css3", "bootstrap", "tailwind"
    ],

    "SQL": [
        "sql", "mysql", "postgresql", "sqlite"
    ],

    "MongoDB": [
        "mongodb", "mongo db"
    ],

    "Power BI": [
        "power bi", "powerbi"
    ],

    "Excel": [
        "excel", "ms excel", "advanced excel", "vlookup",
        "pivot table", "index match"
    ],

    "Pandas": [
        "pandas"
    ],

    "NumPy": [
        "numpy"
    ],

    "PySpark": [
        "pyspark", "spark"
    ],

    "Machine Learning": [
        "machine learning", "scikit-learn", "sklearn"
    ],

    "Deep Learning": [
        "deep learning", "tensorflow", "pytorch", "keras"
    ],

    "Generative AI": [
        "generative ai", "genai", "llm", "large language model",
        "prompt engineering", "langchain", "rag"
    ],

    "Streamlit": [
        "streamlit"
    ],

    "Git": [
        "git", "github", "gitlab"
    ],

    "AWS": [
        "aws", "amazon web services"
    ],

    "Azure": [
        "azure", "microsoft azure"
    ],

    "Docker": [
        "docker", "containerization"
    ],

    "Linux": [
        "linux", "ubuntu"
    ],

    "C++": [
        "c++", "cpp"
    ],

    "C": [
        "c programming", "c language"
    ],

    "Data Analysis": [
        "data analysis", "data analytics", "data cleaning"
    ],

    "Power Automate": [
        "power automate", "microsoft power automate"
    ],

    "REST API": [
        "rest api", "restful api", "api integration"
    ],

    "OOP": [
        "oops", "object oriented programming", "oop"
    ],

    "Networking": [
        "computer networks", "networking", "tcp/ip"
    ],

    "Cybersecurity": [
        "cybersecurity", "information security"
    ]
}


# =====================================================
# PYTHON SKILL EXTRACTION FUNCTION
# =====================================================

def python_skill_extraction(resume_text):

    text = resume_text.lower()

    detected_skills = []

    for skill, aliases in SKILL_DATABASE.items():

        for alias in aliases:

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(alias.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                detected_skills.append(skill)
                break

    detected_skills = list(dict.fromkeys(detected_skills))

    # Fallback for resumes containing common job titles
    title_keywords = {
        "python developer": ["Python", "Django"],
        "backend developer": ["Python", "SQL", "REST API"],
        "data analyst": ["SQL", "Excel", "Data Analysis"],
        "data scientist": ["Python", "Machine Learning"],
        "frontend developer": ["HTML", "CSS", "JavaScript"],
        "full stack developer": [
            "Python", "JavaScript", "HTML", "CSS", "SQL"
        ],
        "ai engineer": ["Python", "Machine Learning", "Generative AI"],
        "software engineer": ["Python", "SQL", "OOP"],
        "mis executive": ["Excel", "SQL", "Data Analysis"]
    }

    for title, skills in title_keywords.items():

        if title in text:
            detected_skills.extend(skills)

    detected_skills = list(dict.fromkeys(detected_skills))

    if not detected_skills:
        raise ValueError(
            "No recognizable skills found in resume. "
            "Please try keyword search instead."
        )

    search_query = generate_python_job_keywords(
        detected_skills
    )

    return {
        "summary": "",
        "skills": detected_skills,
        "search_query": search_query,
        "analysis_method": "Python Fallback"
    }


# =====================================================
# GENERATE JOB KEYWORDS USING PYTHON
# =====================================================

def generate_python_job_keywords(skills):

    skills_lower = {skill.lower() for skill in skills}

    keywords = []

    if "python" in skills_lower:
        if "django" in skills_lower:
            keywords.append("Python Django Developer")

        if "fastapi" in skills_lower:
            keywords.append("Python FastAPI Developer")

        if "flask" in skills_lower:
            keywords.append("Python Flask Developer")

        if not any(
            framework in skills_lower
            for framework in ["django", "fastapi", "flask"]
        ):
            keywords.append("Python Developer")

    if "data analysis" in skills_lower or "pandas" in skills_lower:
        keywords.append("Data Analyst")

    if "machine learning" in skills_lower:
        keywords.append("Machine Learning Engineer")

    if "generative ai" in skills_lower:
        keywords.append("Generative AI Developer")

    if "power bi" in skills_lower or "excel" in skills_lower:
        keywords.append("MIS Executive Data Analyst")

    if "javascript" in skills_lower or "react" in skills_lower:
        keywords.append("Frontend Developer")

    if "java" in skills_lower:
        keywords.append("Java Developer")

    if "fastapi" in skills_lower or "django" in skills_lower:
        keywords.append("Backend Developer")

    if "power automate" in skills_lower:
        keywords.append("Power Automate Developer")

    if "rest api" in skills_lower:
        keywords.append("API Developer")

    # Use skills directly if no specific title was identified
    if not keywords:
        keywords.append(
            " ".join(skills[:4]) + " Developer"
        )

    return " ".join(keywords[:4])


# =====================================================
# CREATE MULTIPLE SEARCH QUERIES
# =====================================================

def create_search_queries(search_keyword, resume_profile=None):

    queries = []

    if search_keyword:
        queries.append(search_keyword.strip())

    if resume_profile:

        skills = resume_profile.get("skills", [])

        for skill in skills[:5]:

            if skill.lower() in ["python", "java", "javascript"]:
                queries.append(f"{skill} Developer")

            elif skill.lower() in ["sql", "excel", "power bi"]:
                queries.append(f"{skill} Analyst")

            else:
                queries.append(f"{skill} Jobs")

    # Remove duplicates while preserving order
    unique_queries = []

    for query in queries:

        query = query.strip()

        if query and query.lower() not in {
            item.lower() for item in unique_queries
        }:
            unique_queries.append(query)

    return unique_queries[:5]


# =====================================================
# JOB DATA HELPERS
# =====================================================

def get_value(job, *keys):

    for key in keys:

        value = job.get(key)

        if value is not None and value != "":

            if isinstance(value, (dict, list)):
                return json.dumps(value, ensure_ascii=False)

            return str(value).strip()

    return "Not specified"


# =====================================================
# JOB NORMALIZATION
# =====================================================

def normalize_jobs(jobs, source):

    normalized = []

    for job in jobs or []:

        if not isinstance(job, dict):
            continue

        title = get_value(
            job,
            "title",
            "jobTitle",
            "job_title",
            "name"
        )

        if title == "Not specified":
            continue

        normalized.append({

            "title": title,

            "company": get_value(
                job,
                "company",
                "companyName",
                "company_name",
                "employer"
            ),

            "location": get_value(
                job,
                "location",
                "jobGeo",
                "place",
                "city"
            ),

            "description": get_value(
                job,
                "description",
                "snippet",
                "job_description",
                "jobDescription"
            ),

            "employment_type": get_value(
                job,
                "employment_type",
                "type",
                "jobType"
            ),

            "work_model": get_value(
                job,
                "work_model",
                "workModel",
                "remote"
            ),

            "salary": get_value(
                job,
                "salary",
                "salary_range"
            ),

            "posted": get_value(
                job,
                "updated",
                "created_at",
                "pubDate",
                "date"
            ),

            "url": get_value(
                job,
                "url",
                "link",
                "job_url",
                "apply_url"
            ),

            "source": source,
            "match_score": None

        })

    return normalized


# =====================================================
# JOBVETTA API
# =====================================================

def fetch_jobvetta(keyword, location, days):

    if not JOBVETTA_API_KEY:
        return []

    url = "https://api.jobvetta.com/v1/jobs"

    headers = {
        "Authorization": f"Bearer {JOBVETTA_API_KEY}",
        "Accept": "application/json"
    }

    params = {
        "q": keyword,
        "location": location,
        "days": days,
        "limit": 15
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        return data.get("jobs", []) if isinstance(data, dict) else []

    except Exception as error:
        logging.warning("Jobvetta API: %s", error)
        return []


# =====================================================
# JOOBLE API
# =====================================================

def fetch_jooble(keyword, location):

    if not JOOBLE_API_KEY:
        return []

    url = f"https://in.jooble.org/api/{JOOBLE_API_KEY}"

    payload = {
        "keywords": keyword,
        "location": location,
        "page": 1,
        "ResultOnPage": 15,
        "SearchMode": 0,
        "companysearch": False
    }

    try:

        response = requests.post(
            url,
            json=payload,
            headers={
                "Content-Type": "application/json"
            },
            timeout=TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        return data.get("jobs", []) if isinstance(data, dict) else []

    except Exception as error:
        logging.warning("Jooble API: %s", error)
        return []


# =====================================================
# EGIG API
# =====================================================

def fetch_egig(keyword, location):

    params = {
        "q": keyword,
        "limit": 15
    }

    if location.lower() not in [
        "india",
        "all india",
        "anywhere"
    ]:
        params["location"] = location

    try:

        response = requests.get(
            "https://egig.in/api/open/jobs",
            params=params,
            headers={
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0"
            },
            timeout=TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if isinstance(data, dict):
            return (
                data.get("jobs", []),
                data.get("see_all_url", "")
            )

        return [], ""

    except Exception as error:
        logging.warning("eGig API: %s", error)
        return [], ""


# =====================================================
# PARALLEL JOB FETCHING
# =====================================================

def fetch_all_jobs(keywords, location, days):

    all_jobs = []
    source_counts = {
        "Jobvetta": 0,
        "Jooble": 0,
        "eGig": 0
    }

    egig_url = ""

    tasks = {}

    with ThreadPoolExecutor(max_workers=12) as executor:

        for keyword in keywords:

            if JOBVETTA_API_KEY:
                future = executor.submit(
                    fetch_jobvetta,
                    keyword,
                    location,
                    days
                )
                tasks[future] = ("Jobvetta", keyword)

            if JOOBLE_API_KEY:
                future = executor.submit(
                    fetch_jooble,
                    keyword,
                    location
                )
                tasks[future] = ("Jooble", keyword)

            future = executor.submit(
                fetch_egig,
                keyword,
                location
            )
            tasks[future] = ("eGig", keyword)

        for future in as_completed(tasks):

            source, keyword = tasks[future]

            try:

                result = future.result()

                if source == "eGig":
                    raw_jobs, found_url = result

                    if found_url:
                        egig_url = found_url

                else:
                    raw_jobs = result

                normalized = normalize_jobs(
                    raw_jobs,
                    source
                )

                all_jobs.extend(normalized)

                source_counts[source] += len(normalized)

            except Exception as error:
                logging.warning(
                    "%s failed for %s: %s",
                    source,
                    keyword,
                    error
                )

    return all_jobs, source_counts, egig_url


# =====================================================
# REMOVE DUPLICATES
# =====================================================

def remove_duplicates(jobs):

    unique = {}

    for job in jobs:

        url = job["url"]

        if url != "Not specified":

            key = re.sub(
                r"[^a-z0-9]",
                "",
                url.lower()
            )

        else:

            key = (
                job["title"].lower()
                + job["company"].lower()
                + job["location"].lower()
            )

        if key not in unique:
            unique[key] = job

    return list(unique.values())


# =====================================================
# RESUME MATCHING
# =====================================================

STOP_WORDS = {
    "the", "and", "for", "with", "from",
    "that", "this", "are", "you", "your",
    "our", "will", "have", "has", "was",
    "were", "job", "role", "work", "experience",
    "required", "skills", "knowledge", "ability",
    "developer", "engineer", "analyst"
}


def tokenize(text):

    words = re.findall(
        r"[a-zA-Z][a-zA-Z0-9+#.]{1,}",
        str(text).lower()
    )

    return {
        word for word in words
        if word not in STOP_WORDS
    }


def match_jobs(resume_profile, jobs):

    resume_skills = resume_profile.get("skills", [])

    resume_text = " ".join(map(str, resume_skills))

    resume_words = tokenize(resume_text)

    # Include known skills in matching, not only individual tokens
    for skill in resume_skills:
        resume_words.update(tokenize(skill))

    for job in jobs:

        job_text = " ".join([
            job["title"],
            job["description"],
            job["employment_type"],
            job["work_model"]
        ])

        job_words = tokenize(job_text)

        if not resume_words or not job_words:
            score = 0.0
        else:
            overlap = len(resume_words.intersection(job_words))

            score = round(
                overlap / len(resume_words) * 100,
                1
            )

            score = min(score, 99.0)

        job["match_score"] = score

    return sorted(
        jobs,
        key=lambda item: item["match_score"],
        reverse=True
    )


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("⚙️ Search Settings")

location = st.sidebar.text_input(
    "Job Location",
    value="India"
)

days = st.sidebar.slider(
    "Jobs posted within days",
    min_value=1,
    max_value=90,
    value=30
)

st.sidebar.caption(
    "Sources: Jobvetta, Jooble and eGig"
)

st.sidebar.caption(
    "Maximum 30 unique jobs"
)


# =====================================================
# SEARCH MODE
# =====================================================

st.subheader("🔎 Find Jobs")

search_mode = st.radio(
    "Choose search method",
    [
        "Search by keyword",
        "Upload resume"
    ],
    horizontal=True
)

keyword = ""
uploaded_file = None

if search_mode == "Search by keyword":

    keyword = st.text_input(
        "Enter Job Keyword",
        placeholder="Python Developer, Django Developer, Data Analyst"
    )

else:

    uploaded_file = st.file_uploader(
        "Upload Your Resume",
        type=["pdf", "docx", "txt"]
    )


# =====================================================
# SEARCH BUTTON
# =====================================================

search_clicked = st.button(
    "🚀 Find Jobs",
    type="primary",
    use_container_width=True
)


# =====================================================
# MAIN APPLICATION
# =====================================================

if search_clicked:

    resume_profile = {}
    search_keyword = keyword.strip()
    search_method = "Keyword Search"

    # -------------------------------------------------
    # KEYWORD SEARCH
    # -------------------------------------------------

    if search_mode == "Search by keyword":

        if not search_keyword:
            st.error("Please enter a job keyword.")
            st.stop()

    # -------------------------------------------------
    # RESUME SEARCH
    # -------------------------------------------------

    else:

        if not uploaded_file:
            st.error("Please upload your resume.")
            st.stop()

        with st.spinner("Extracting resume text..."):

            resume_text = extract_resume_text(uploaded_file)

        if len(resume_text.strip()) < 30:
            st.error("Could not extract sufficient resume text.")
            st.stop()

        # -------------------------------------------------
        # GEMINI FIRST, PYTHON FALLBACK SECOND
        # -------------------------------------------------

        try:

            with st.spinner("Analyzing resume with Gemini AI..."):

                resume_profile = analyze_resume(resume_text)

            search_keyword = resume_profile.get(
                "search_query",
                ""
            ).strip()

            if not resume_profile.get("skills"):
                raise ValueError("Gemini did not detect any skills.")

            if not search_keyword:
                search_keyword = generate_python_job_keywords(
                    resume_profile["skills"]
                )

            search_method = "Gemini AI"

            st.success("Resume processed successfully using Gemini AI.")

        except Exception as gemini_error:

            logging.warning(
                "Gemini analysis failed. Using Python fallback: %s",
                gemini_error
            )

            try:

                with st.spinner(
                    "Gemini unavailable. Extracting skills using Python..."
                ):

                    resume_profile = python_skill_extraction(
                        resume_text
                    )

                    search_keyword = resume_profile["search_query"]

                    search_method = "Python Fallback"

                st.warning(
                    "Gemini analysis was unavailable. "
                    "Python-based skill extraction is being used. "
                    "Job search will continue."
                )

            except Exception as fallback_error:

                st.error(
                    f"Could not extract job skills: {fallback_error}"
                )

                st.info(
                    "Please try searching directly using a job keyword."
                )

                st.stop()

    # -------------------------------------------------
    # CREATE SEARCH KEYWORDS
    # -------------------------------------------------

    search_queries = create_search_queries(
        search_keyword,
        resume_profile if resume_profile else None
    )

    if not search_queries:
        st.error("Could not generate job search keywords.")
        st.stop()

    # -------------------------------------------------
    # PARALLEL JOB FETCHING
    # -------------------------------------------------

    with st.spinner(
        f"Fetching jobs for {len(search_queries)} search queries..."
    ):

        all_jobs, source_counts, egig_url = fetch_all_jobs(
            search_queries,
            location.strip(),
            days
        )

    # -------------------------------------------------
    # DEDUPLICATION
    # -------------------------------------------------

    all_jobs = remove_duplicates(all_jobs)

    all_jobs = all_jobs[:MAX_JOBS]

    # -------------------------------------------------
    # RESUME MATCHING
    # -------------------------------------------------

    if resume_profile:

        with st.spinner("Matching jobs with your resume..."):

            matched_jobs = match_jobs(
                resume_profile,
                all_jobs
            )

    else:

        matched_jobs = all_jobs

    # -------------------------------------------------
    # SEARCH SUMMARY
    # -------------------------------------------------

    st.subheader("📊 Search Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Unique Jobs",
        len(matched_jobs)
    )

    col2.metric(
        "Search Method",
        search_method
    )

    col3.metric(
        "Maximum Jobs",
        MAX_JOBS
    )

    st.caption(
        "Search keywords: " + " | ".join(search_queries)
    )

    st.caption(
        " | ".join(
            f"{source}: {count}"
            for source, count in source_counts.items()
        )
    )

    # -------------------------------------------------
    # NO JOBS FOUND
    # -------------------------------------------------

    if not matched_jobs:

        st.warning(
            "No jobs found. Try another keyword or location."
        )

        if egig_url:
            st.markdown(f"[View eGig Jobs]({egig_url})")

        st.stop()

    # -------------------------------------------------
    # DISPLAY RESULTS
    # -------------------------------------------------

    st.success(
        f"Found {len(matched_jobs)} unique jobs!"
    )

    st.subheader("💼 Job Results")

    for index, job in enumerate(matched_jobs, start=1):

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.markdown(
                    f"### {index}. {job['title']}"
                )

                st.write(
                    f"🏢 **Company:** {job['company']}"
                )

                st.write(
                    f"📍 **Location:** {job['location']}"
                )

                st.caption(
                    f"Source: {job['source']}"
                )

            with col2:

                if job["match_score"] is not None:

                    st.metric(
                        "Match",
                        f"{job['match_score']}%"
                    )

            st.write(
                f"**Posted:** {job['posted']}"
            )

            st.write(
                f"**Employment:** {job['employment_type']}"
            )

            st.write(
                f"**Work Model:** {job['work_model']}"
            )

            st.write(
                f"**Salary:** {job['salary']}"
            )

            if job["description"] != "Not specified":

                st.write("**Description:**")

                st.write(
                    job["description"][:650]
                )

            if job["url"].startswith(("https://", "http://")):

                st.link_button(
                    "Apply / View Job",
                    job["url"]
                )

    # -------------------------------------------------
    # DOWNLOAD RESULTS
    # -------------------------------------------------

    st.divider()

    json_data = json.dumps(
        matched_jobs,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        "⬇️ Download Job Results",
        data=json_data,
        file_name="ai_job_match_results.json",
        mime="application/json",
        use_container_width=True
    )

else:

    st.info(
        "Search using a keyword or upload your resume to find relevant jobs."
    )
