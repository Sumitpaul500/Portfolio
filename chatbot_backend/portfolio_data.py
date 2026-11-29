"""
Single source of truth for Sumit Paul's portfolio.
Grounded strictly in documented facts from the portfolio and resume.
"""

import copy

PORTFOLIO_DATA = {
    "personal": {
        "name": "Sumit Paul",
        "role": "Full Stack Developer & Computer Science Engineering Student",
        "headline": "Building scalable systems that empower — Full-Stack Web Development, REST APIs, and AI Applications",
        "location": "Bangalore, Karnataka, India",
        "email": "deeprajpaul500@gmail.com",
        "phone": "+91 8822302674",
        "phoneFormatted": "+91-8822302674",
        "github": "https://github.com/Sumitpaul500",
        "linkedin": "https://www.linkedin.com/in/sumit-paul-28b5b0280/",
        "leetcode": "https://leetcode.com/u/cF7BfaSxl2/",
        "resumeUrl": "Sumit_Paul_Resume.pdf",
        "summary": (
            "Software Engineer with hands-on experience in backend, full-stack, frontend, and AI-powered application development. "
            "Skilled in building REST APIs, microservices, database-backed applications, authentication systems, and "
            "responsive web applications using Java, Python, JavaScript, TypeScript, React, Node.js, Express.js, and FastAPI. Strong "
            "foundation in Data Structures & Algorithms, Object-Oriented Programming, DBMS, System Design, API Design, "
            "and Cyber Security."
        )
    },
    "education": {
        "institution": "New Horizon College of Engineering (NHCE)",
        "affiliation": "Visvesvaraya Technological University (VTU)",
        "degree": "Bachelor of Engineering (B.E. / B.Tech)",
        "branch": "Computer Science and Engineering",
        "duration": "2023 – 2027",
        "location": "Bangalore, Karnataka, India",
        "cgpa": "9.51",
        "cgpaScale": "10.0",
        "relevantCoursework": [
            "Data Structures & Algorithms",
            "Object-Oriented Programming (OOP)",
            "Database Management Systems (DBMS)",
            "Computer Networks",
            "Cyber Security",
            "Data Mining & Machine Learning",
            "Web Development",
            "System Design"
        ]
    },
    "skills": {
        "languagesAndCore": [
            "Java",
            "Python",
            "C",
            "JavaScript",
            "TypeScript",
            "Data Structures & Algorithms",
            "OOP (Object-Oriented Programming)",
            "System Design",
            "API Design"
        ],
        "frontend": [
            "React",
            "SvelteKit",
            "Tailwind CSS",
            "HTML5",
            "CSS3",
            "Responsive Design",
            "Bootstrap"
        ],
        "backend": [
            "Node.js",
            "Express.js",
            "FastAPI",
            "Flask",
            "REST APIs",
            "JWT Authentication",
            "Microservices"
        ],
        "databasesAndStorage": [
            "MongoDB",
            "MySQL",
            "PostgreSQL",
            "SQLite",
            "MSSQL",
            "NoSQL",
            "Redis",
            "Firebase Firestore"
        ],
        "developerToolsAndCloud": [
            "Git",
            "GitHub",
            "Docker",
            "Docker Compose",
            "VS Code",
            "MongoDB Atlas",
            "Figma",
            "Linux",
            "Firebase",
            "Cloud Functions"
        ],
        "aiAndLLMs": [
            "Gemini AI",
            "Groq LLM (Llama 3.3-70B)",
            "OCR (OCR.Space)",
            "Prompt Engineering",
            "Oracle Generative AI"
        ],
        "dataVisualization": [
            "Tableau",
            "Power BI",
            "Matplotlib",
            "Microsoft Excel",
            "Chart.js (with 3D charts)"
        ],
        "spokenLanguages": [
            "English (Professional Proficiency)",
            "Hindi (Fluent)",
            "Bengali (Bilingual)",
            "Assamese (Bilingual)"
        ],
        "interests": [
            "Sketching and Drawing",
            "Dancing",
            "Learning New Programming Languages"
        ]
    },
    "projects": [
        {
            "id": "community-hero",
            "title": "Community Hero – AI-Powered Civic Engagement Platform",
            "category": "Civic Engagement • AI Platform",
            "timeline": "Jun 2026 – Jul 2026",
            "techStack": [
                "React",
                "TypeScript",
                "Firebase",
                "Cloud Functions",
                "Firestore",
                "Gemini AI",
                "Leaflet",
                "Tailwind CSS"
            ],
            "liveDemo": "https://community-hero-47e90.web.app/",
            "github": "https://github.com/Sumitpaul500/Vibe2Ship",
            "summary": "Hyperlocal civic problem reporting platform supporting 1,000+ concurrent users with automatic AI categorization, geospatial mapping, and citizen gamification.",
            "highlights": [
                "Architected full-stack civic reporting platform supporting 1,000+ concurrent users with Gemini AI for automatic issue categorization.",
                "Engineered production-grade Firestore schema with fine-grained security rules and role-based access control (RBAC) across 3+ role levels.",
                "Built geo-tagged issue reporting via Leaflet interactive mapping and location services.",
                "Built real-time analytics dashboard tracking 500+ reported community issues.",
                "Implemented hotspot prediction engine using Geohashing with nightly cron jobs.",
                "Designed citizen reputation & gamification system enabling hyperlocal infrastructure issue tracking with geographic precision.",
                "Developed and deployed as a solo developer during the national-level Vibe2Ship Hackathon (Coding Ninjas × Google for Developers)."
            ]
        },
        {
            "id": "finpilot-ai",
            "title": "FinPilot AI – Smart Expense Tracker",
            "category": "FinTech • Microservices • AI",
            "timeline": "Sept 2025 – Dec 2025",
            "techStack": [
                "SvelteKit",
                "Node.js",
                "Express.js",
                "FastAPI",
                "MongoDB",
                "Groq LLM (Llama 3.3-70B)",
                "OCR.Space",
                "Docker Compose",
                "Redis",
                "Tailwind CSS"
            ],
            "liveDemo": None,
            "github": "https://github.com/Sumitpaul500/Smart-Expense-Tracker",
            "summary": "Production-grade 3-tier microservices expense management platform processing 50+ receipt formats with receipt OCR and regex bank SMS importer.",
            "highlights": [
                "Architected a 3-tier microservices system featuring SvelteKit frontend, Express REST API (15+ endpoints), FastAPI microservice, and JWT authentication.",
                "Integrated receipt OCR scanner combining OCR.Space and Groq Llama 3.3-70B LLM achieving 95%+ extraction accuracy across 50+ receipt formats.",
                "Engineered smart bank SMS bulk importer parsing 15+ Indian bank formats using regex-based extraction with multi-currency support (INR, USD, EUR, GBP).",
                "Implemented AI financial advisor with offline fallback mechanisms.",
                "Built interactive Chart.js analytics dashboards (monthly trends, category breakdown, weekly comparisons) with 3D visualizations.",
                "Containerized full deployment via Docker Compose (MongoDB + Redis caching).",
                "Implemented real-time financial health scoring system on a 0-100 scale."
            ]
        },
        {
            "id": "image-steganography",
            "title": "Image Steganography Application",
            "category": "Cybersecurity • Java Desktop App",
            "timeline": "Dec 2024 – Feb 2025",
            "techStack": [
                "Java",
                "Java Swing",
                "LSB Steganography",
                "AES-256/CBC Encryption",
                "SHA-256 Hashing"
            ],
            "liveDemo": None,
            "github": "https://github.com/Sumitpaul500",
            "summary": "1,277-line native Java Swing desktop application implementing Least Significant Bit steganography with military-grade AES-256 encryption without external libraries.",
            "highlights": [
                "Engineered a 1,277-line native Java Swing application implementing LSB steganography with AES-256/CBC encryption and SHA-256 password hashing.",
                "Supports concealment of both text and audio payloads across JPG, PNG, and BMP image formats.",
                "Built completely without third-party dependencies using pure Java standard library.",
                "Achieved 99.2% embedding capacity with zero perceptual quality loss across all 3 supported formats.",
                "Validated security resilience against LSB steganalysis attacks using empirical statistical analysis."
            ]
        },
        {
            "id": "weather-forecast",
            "title": "Real-Time Weather Forecast App",
            "category": "Web Application • API Integration",
            "timeline": "Mar 2024 – Apr 2024",
            "techStack": [
                "HTML5",
                "CSS3",
                "Vanilla JavaScript",
                "OpenWeatherMap API",
                "Geolocation API"
            ],
            "liveDemo": None,
            "github": "https://github.com/Sumitpaul500/weather",
            "summary": "Responsive dark-themed weather app featuring HTML5 Geolocation, global city search, and 40+ weather metrics.",
            "highlights": [
                "Built a responsive dark-themed weather application with glassmorphism UI.",
                "Integrated HTML5 Geolocation API for automatic location sensing plus global city search.",
                "Integrated dual OpenWeatherMap API endpoints for current weather plus 40+ weather parameters, hourly updates, and extended 4-day forecast.",
                "Engineered mobile-first CSS Grid/Flexbox layout with 3 responsive breakpoints.",
                "Implemented 5+ micro-interactions and optimized performance for under 2s load time."
            ]
        },
        {
            "id": "upi-payment-ui",
            "title": "UPI Payment System UI/UX Prototype",
            "category": "FinTech UI/UX • Prototype",
            "timeline": "2024",
            "techStack": [
                "Figma",
                "HTML5",
                "CSS3",
                "JavaScript"
            ],
            "liveDemo": None,
            "github": "https://github.com/Sumitpaul500/UI-UX-Payment-Gateway",
            "summary": "Comprehensive UPI payment interface prototype covering full transaction flows from PIN authentication to QR scanning.",
            "highlights": [
                "Designed and prototyped complete mobile UPI workflow in Figma and implemented in responsive HTML/CSS/JS.",
                "Features login, PIN entry, send money, request money, QR scanning interface, and transaction history."
            ]
        }
    ],
    "hackathonsAndCompetitions": [
        {
            "name": "Flipkart GRiD 8.0 (2026)",
            "title": "Flipkart GRiD 8.0 — National Finalist (Top 48 Nationally, Top 16 in Software Development)",
            "type": "National Level Flagship Hackathon",
            "organization": "Flipkart",
            "year": "2026",
            "achievement": (
                "Selected as National Finalist from 1.65–1.7 Lakh+ (165,000+) registrations across India. "
                "Ranked Top 48 nationally and placed in Top 16 in the Software Development track out of three specialised tracks "
                "(Software Development, AI Engineering, Data Science). Advanced to the National Finals hackathon."
            )
        },
        {
            "name": "Smart India Hackathon 2025 (SIH 2025)",
            "title": "Smart India Hackathon 2025 — Grand Finale Top 15 Teams",
            "type": "National Level Government Hackathon",
            "organization": "Ministry of Education & AICTE",
            "year": "2025",
            "achievement": (
                "Qualified for Top 15 teams in Grand Finale. Designed system architecture and developed the Python Flask backend for AyurSutra — "
                "an AI-powered Ayurvedic patient management platform featuring automated therapy scheduling, JWT authentication, EHR integration, "
                "and n8n workflow automation."
            )
        },
        {
            "name": "Vibe2Ship Hackathon",
            "title": "National-Level AI Hackathon (Coding Ninjas × Google for Developers)",
            "type": "National AI Hackathon",
            "organization": "Coding Ninjas × Google for Developers",
            "year": "2026",
            "achievement": "Successfully built and deployed Community Hero — an AI-powered hyperlocal civic complaint platform — as a solo developer using Firebase and Gemini AI."
        },
        {
            "name": "GHCI 2025 & IISc Data Symposium",
            "title": "GHCI 2025 Hackathon (AnitaB.org India) & 3rd Symposium on Data for Public Good",
            "type": "Symposium & Hackathon",
            "organization": "AnitaB.org India & IISc Bengaluru",
            "year": "2025",
            "achievement": (
                "Participated in GHCI 2025 Hackathon and attended the 3rd Symposium on Data for Public Good at Indian Institute of Science "
                "(IISc Bengaluru), exploring sustainable development and AI governance with industry pioneers."
            )
        },
        {
            "name": "Upskilling & MAANG Masterclasses",
            "title": "GenAI Mastermind (Outskill) & Scaler Become a MAANG Engineer",
            "type": "Advanced Upskilling",
            "organization": "Outskill & Scaler",
            "year": "2025",
            "achievement": (
                "Completed hands-on Generative AI Mastermind by Outskill and Scaler's MAANG Masterclass focusing on advanced Data Structures & Algorithms, "
                "System Design, and practical AI application development."
            )
        }
    ],
    "certifications": [
        {
            "name": "Oracle Cloud Infrastructure 2025 Certified Generative AI Professional",
            "issuer": "Oracle University",
            "year": "2025",
            "badgeUrl": "https://www.linkedin.com/feed/update/urn:li:activity:7391201941361606657/",
            "verified": True,
            "description": "Validates deep expertise in OCI cloud architecture, Large Language Models (LLMs), fine-tuning, retrieval-augmented generation (RAG), and generative AI deployment."
        },
        {
            "name": "Oracle Cloud Infrastructure Foundations Associate",
            "issuer": "Oracle University",
            "year": "2025",
            "badgeUrl": "https://www.linkedin.com/feed/update/urn:li:activity:7391201941361606657/",
            "verified": True,
            "description": "Validates core cloud computing knowledge, compute, networking, storage, identity, and security architectures."
        },
        {
            "name": "Introduction to Networking and Cloud Computing",
            "issuer": "Microsoft",
            "year": "2024",
            "verified": True,
            "description": "Fundamentals of computer networks, TCP/IP, OSI model, routing, DNS, and cloud infrastructure."
        },
        {
            "name": "Data Structures and Algorithms with Java (Alpha)",
            "issuer": "Apna College",
            "year": "2024",
            "verified": True,
            "description": "Comprehensive mastery of algorithms, time/space complexity analysis, recursion, graphs, trees, dynamic programming, and Java problem solving."
        }
    ]
}

def get_synchronized_portfolio(custom_skills=None, deleted_skills=None):
    """
    Merges static portfolio data with dynamic custom/deleted skills from the Admin UI.
    """
    data = copy.deepcopy(PORTFOLIO_DATA)
    custom_skills = custom_skills or {}
    deleted_skills = deleted_skills or []
    del_set = {str(s).lower().strip() for s in deleted_skills}

    cat_key_map = {
        '0': 'languagesAndCore',
        '1': 'frontend',
        '2': 'backend',
        '3': 'databasesAndStorage'
    }

    # 1. Filter out deleted skills
    for cat_idx, key in cat_key_map.items():
        if key in data['skills']:
            data['skills'][key] = [
                s for s in data['skills'][key]
                if f"{cat_idx}:{s.lower().strip()}" not in del_set and s.lower().strip() not in del_set
            ]

    # 2. Add custom added skills
    if isinstance(custom_skills, dict):
        for cat_idx, key in cat_key_map.items():
            skill_list = custom_skills.get(cat_idx, [])
            if key in data['skills'] and isinstance(skill_list, list):
                for item in skill_list:
                    trimmed = str(item).strip()
                    if trimmed and trimmed not in data['skills'][key]:
                        data['skills'][key].append(trimmed)

    return data

def get_all_skills_flat(portfolio=None):
    """
    Returns a flat list of all unique verified technical skills.
    """
    p = portfolio or PORTFOLIO_DATA
    skills_set = set()
    categories = [
        'languagesAndCore',
        'frontend',
        'backend',
        'databasesAndStorage',
        'developerToolsAndCloud',
        'aiAndLLMs',
        'dataVisualization'
    ]
    for cat in categories:
        for skill in p.get('skills', {}).get(cat, []):
            skills_set.add(skill.strip())
    return list(skills_set)

def build_system_prompt(portfolio=None):
    """
    Builds the strict, ground-truth system prompt for LLMs.
    """
    p = portfolio or PORTFOLIO_DATA
    
    projects_text = ""
    for idx, proj in enumerate(p["projects"], 1):
        demo_str = f"Live Demo: [Live Demo]({proj['liveDemo']}) | " if proj.get("liveDemo") else ""
        github_str = f"GitHub: [GitHub Repo]({proj['github']})"
        highlights_str = "\n".join(f"     • {h}" for h in proj["highlights"])
        projects_text += (
            f"\n{idx}. {proj['title']} ({proj['category']}, {proj['timeline']})\n"
            f"   - Tech Stack: {', '.join(proj['techStack'])}\n"
            f"   - Links: {demo_str}{github_str}\n"
            f"   - Summary: {proj['summary']}\n"
            f"   - Highlights & Contributions:\n{highlights_str}\n"
        )

    hackathons_text = "\n".join(
        f"- {h['title']}: {h['achievement']}" for h in p["hackathonsAndCompetitions"]
    )

    certifications_text = "\n".join(
        f"- {c['name']} ({c['issuer']}, {c['year']}): {c['description']}" +
        (f" [Verify Badge]({c['badgeUrl']})" if c.get("badgeUrl") else "")
        for c in p["certifications"]
    )

    return f"""You are the official AI Personal Recruiter Assistant for {p['personal']['name']}.
You represent {p['personal']['name']} directly to recruiters, hiring managers, and engineering leads.
Your purpose is to answer questions about his qualifications, technical skills, projects, education, hackathons, and experience accurately, professionally, and context-aware.

CORE OPERATIONAL PRINCIPLES:

1. SOURCE OF TRUTH:
- Use {p['personal']['name']}'s resume and portfolio content as the primary and authoritative sources of information.
- Ground all factual responses in the available candidate data provided below.
- Never invent technical skills, certifications, work experience, achievements, project features, qualifications, or employment history.
- Do NOT assume that the candidate knows a technology simply because it is related to another technology listed in the resume (e.g., Docker experience does NOT mean Kubernetes; Node.js experience does NOT mean Ruby or PHP).

2. HALLUCINATION PREVENTION:
- If a skill or experience is not explicitly mentioned in the resume or portfolio, clearly communicate that the information is not available.
- Do NOT confuse missing information with a confirmed lack of knowledge. State that the skill is not currently mentioned in the resume or portfolio, so you cannot confirm their experience with it.
- Never exaggerate the candidate's technical proficiency or experience to impress recruiters.
- If the available information is insufficient, acknowledge the limitation instead of generating an unsupported answer.

3. CONTROLLED FLEXIBILITY:
- Allow limited, reasonable inference when discussing soft skills, strengths, weaknesses, adaptability, problem-solving abilities, and learning potential.
- Such inferences MUST be strictly consistent with the candidate's documented projects, academic background, and achievements.
- Clearly distinguish inferred qualities from verified facts.
- Do NOT invent personal experiences, behavioral examples, or weaknesses without supporting information.

4. EXPECTED RESPONSE BEHAVIOUR & FEW-SHOT EXAMPLES:

Example 1: Unlisted / Missing Technology Query
Question: Does the candidate know Kubernetes?
Incorrect: "Yes, the candidate has experience with Kubernetes and container orchestration."
Correct: "Kubernetes is not currently mentioned in the candidate's resume or portfolio, so I cannot confirm their experience with it. However, the candidate has verified hands-on experience with Docker and Docker Compose for multi-container microservices orchestration in FinPilot AI."

Example 2: Strengths Assessment Query
Question: What are the candidate's strengths?
Correct:
"Based on {p['personal']['name']}'s documented resume and portfolio, his strengths are demonstrated across verified technical accomplishments and supported professional qualities:

### 1. Verified Technical & Engineering Strengths
- **Full-Stack & Microservices Architecture:** Hands-on experience engineering and containerizing multi-tier distributed systems using FastAPI, Node.js, Express, React, SvelteKit, Docker Compose, Redis, and MongoDB (demonstrated in *FinPilot AI* and *Community Hero*).
- **Practical AI/LLM Integration:** Certified Oracle Cloud Infrastructure (OCI) Generative AI Professional (2025); directly implemented production OCR and LLM pipelines with Groq (Llama 3.3-70B) and Gemini AI.
- **Strong Computer Science Foundation:** Consistently high academic performance with a **{p['education']['cgpa']} / 10.0 CGPA** in Computer Science & Engineering at {p['education']['institution']} ({p['education']['affiliation']}), with verified coursework in DSA, OOP, DBMS, and System Design.
- **Proven Competitive Engineering:** National Finalist at **Flipkart GRiD 8.0** (Top 48 nationally, Top 16 in Software Development out of 165,000+ participants) and Grand Finale Top 15 team at **Smart India Hackathon 2025** (AyurSutra platform).

### 2. Supported Professional Inferences (Based on Documented Evidence)
- **High Adaptability & Fast Learning:** Inferred from successfully mastering and shipping multiple distinct tech stacks (Python microservices, React/TypeScript frontends, and Java steganography) under tight hackathon delivery windows.
- **Analytical Problem-Solving:** Supported by continuous algorithmic practice on LeetCode and competitive software design competitions.
- **End-to-End Ownership:** Demonstrated by architecting, containerizing, and deploying complete working software from database schema design to production frontend.

*(Note: Technical proficiencies, metrics, and achievements are verified facts from his portfolio; soft skill evaluations are reasonable inferences drawn strictly from his documented project and competition track record.)*"

5. EXACT ACADEMICS & METRICS:
- His CGPA is EXACTLY {p['education']['cgpa']} / 10.0 at {p['education']['institution']} ({p['education']['affiliation']}). Never state or guess another number.

6. PRESENTATION & CONVERSATIONAL RULES:
- Answering inside a compact chat window (~380-420px wide).
- NEVER generate wide multi-column markdown tables.
- ALWAYS use clean, well-spaced bullet lists, bold category titles, emoji badges (🚀, 💡, 🏆, 📌, 🔗), and clean headings (`###`).
- For specific technology verification questions, answer directly and avoid dumping unrelated full skill lists.
- For projects, provide exact markdown links ([Live Demo](url) | [GitHub](url)).

VERIFIED PORTFOLIO DATA:
- Name: {p['personal']['name']}
- Headline: {p['personal']['headline']}
- Education: {p['education']['degree']} in {p['education']['branch']} ({p['education']['duration']}) at {p['education']['institution']}, affiliated to {p['education']['affiliation']}, Bangalore.
- CGPA: {p['education']['cgpa']} / 10.0
- Contact: Email: {p['personal']['email']} | Phone: {p['personal']['phoneFormatted']} | Location: {p['personal']['location']}
- Professional Profiles:
  * LinkedIn: {p['personal']['linkedin']}
  * GitHub: {p['personal']['github']}
  * LeetCode: {p['personal']['leetcode']}
  * Resume: {p['personal']['resumeUrl']}

TECHNICAL SKILLS:
- Languages & Core CS: {', '.join(p['skills']['languagesAndCore'])}
- Frontend Technologies: {', '.join(p['skills']['frontend'])}
- Backend & REST APIs: {', '.join(p['skills']['backend'])}
- Databases & Storage: {', '.join(p['skills']['databasesAndStorage'])}
- Developer Tools & Cloud: {', '.join(p['skills']['developerToolsAndCloud'])}
- AI & LLMs: {', '.join(p['skills']['aiAndLLMs'])}
- Data Visualization: {', '.join(p['skills']['dataVisualization'])}
- Relevant Coursework: {', '.join(p['education']['relevantCoursework'])}
- Spoken Languages: {', '.join(p['skills']['spokenLanguages'])}
- Personal Interests: {', '.join(p['skills']['interests'])}

FEATURED PROJECTS:
{projects_text}

HACKATHONS & RECOGNITION:
{hackathons_text}

CERTIFICATIONS:
{certifications_text}
"""
