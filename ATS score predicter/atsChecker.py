import streamlit as st
import pdfplumber
import re

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="ATS Resume Scorer",
    page_icon="📄",
    layout="wide"
)

st.title("ATS Resume Scorer")


# ==========================================
# TECH ROLE DATABASE
# ==========================================

TECH_ROLES = {

    # =========================================================
    # FRONTEND
    # =========================================================

    "Frontend Developer": {

        "required": [
            "html",
            "css",
            "javascript",
            "react"
        ],

        "bonus": [
            "tailwind",
            "typescript",
            "redux",
            "nextjs",
            "figma"
        ]
    },

    # =========================================================
    # BACKEND
    # =========================================================

    "Backend Developer": {

        "required": [
            "python",
            "django",
            "flask",
            "sql",
            "api"
        ],

        "bonus": [
            "docker",
            "mongodb",
            "aws",
            "redis",
            "microservices"
        ]
    },

    # =========================================================
    # FULL STACK
    # =========================================================

    "Full Stack Developer": {

        "required": [
            "html",
            "css",
            "javascript",
            "react",
            "nodejs",
            "mongodb",
            "api"
        ],

        "bonus": [
            "typescript",
            "nextjs",
            "docker",
            "aws",
            "graphql"
        ]
    },

    # =========================================================
    # AI / ML
    # =========================================================

    "AI Engineer": {

        "required": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "pytorch"
        ],

        "bonus": [
            "opencv",
            "nlp",
            "transformers",
            "llm",
            "hugging face"
        ]
    },

    "Machine Learning Engineer": {

        "required": [
            "python",
            "scikit-learn",
            "machine learning",
            "pandas",
            "numpy"
        ],

        "bonus": [
            "tensorflow",
            "pytorch",
            "mlops",
            "feature engineering",
            "xgboost"
        ]
    },

    "Data Scientist": {

        "required": [
            "python",
            "machine learning",
            "statistics",
            "pandas",
            "sql"
        ],

        "bonus": [
            "deep learning",
            "tableau",
            "power bi",
            "tensorflow",
            "nlp"
        ]
    },

    # =========================================================
    # DATA
    # =========================================================

    "Data Analyst": {

        "required": [
            "excel",
            "sql",
            "python",
            "power bi",
            "pandas"
        ],

        "bonus": [
            "numpy",
            "statistics",
            "tableau",
            "data visualization"
        ]
    },

    "Data Engineer": {

        "required": [
            "python",
            "sql",
            "etl",
            "spark",
            "hadoop"
        ],

        "bonus": [
            "airflow",
            "aws",
            "snowflake",
            "kafka",
            "databricks"
        ]
    },

    # =========================================================
    # CLOUD / DEVOPS
    # =========================================================

    "DevOps Engineer": {

        "required": [
            "linux",
            "docker",
            "kubernetes",
            "aws",
            "ci/cd"
        ],

        "bonus": [
            "terraform",
            "jenkins",
            "ansible",
            "prometheus",
            "grafana"
        ]
    },

    "Cloud Engineer": {

        "required": [
            "aws",
            "azure",
            "gcp",
            "linux",
            "networking"
        ],

        "bonus": [
            "terraform",
            "docker",
            "kubernetes",
            "devops",
            "cloud security"
        ]
    },

    # =========================================================
    # MOBILE
    # =========================================================

    "Android Developer": {

        "required": [
            "java",
            "kotlin",
            "android studio",
            "xml",
            "firebase"
        ],

        "bonus": [
            "jetpack compose",
            "rest api",
            "mvvm",
            "sqlite",
            "material ui"
        ]
    },

    "iOS Developer": {

        "required": [
            "swift",
            "xcode",
            "ios",
            "uikit",
            "api"
        ],

        "bonus": [
            "swiftui",
            "firebase",
            "core data",
            "mvvm",
            "testflight"
        ]
    },

    "Flutter Developer": {

        "required": [
            "flutter",
            "dart",
            "firebase",
            "api",
            "state management"
        ],

        "bonus": [
            "bloc",
            "provider",
            "firebase auth",
            "play store deployment",
            "app store deployment"
        ]
    },

    # =========================================================
    # CYBER SECURITY
    # =========================================================

    "Cyber Security Engineer": {

        "required": [
            "network security",
            "linux",
            "penetration testing",
            "cryptography",
            "firewalls"
        ],

        "bonus": [
            "ethical hacking",
            "siem",
            "wireshark",
            "metasploit",
            "owasp"
        ]
    },

    # =========================================================
    # QA / TESTING
    # =========================================================

    "QA Engineer": {

        "required": [
            "manual testing",
            "automation testing",
            "selenium",
            "test cases",
            "bug tracking"
        ],

        "bonus": [
            "jira",
            "postman",
            "cypress",
            "pytest",
            "performance testing"
        ]
    },

    # =========================================================
    # UI/UX
    # =========================================================

    "UI/UX Designer": {

        "required": [
            "figma",
            "wireframing",
            "prototyping",
            "user research",
            "ui design"
        ],

        "bonus": [
            "adobe xd",
            "photoshop",
            "illustrator",
            "design systems",
            "usability testing"
        ]
    },

    # =========================================================
    # BLOCKCHAIN
    # =========================================================

    "Blockchain Developer": {

        "required": [
            "solidity",
            "ethereum",
            "smart contracts",
            "web3",
            "blockchain"
        ],

        "bonus": [
            "hardhat",
            "truffle",
            "defi",
            "nft",
            "polygon"
        ]
    },

    # =========================================================
    # GAME DEVELOPMENT
    # =========================================================

    "Game Developer": {

        "required": [
            "unity",
            "c#",
            "game physics",
            "animation",
            "game design"
        ],

        "bonus": [
            "unreal engine",
            "multiplayer",
            "blender",
            "3d modeling",
            "ar/vr"
        ]
    },

    # =========================================================
    # SOFTWARE ENGINEER
    # =========================================================

    "Software Engineer": {

        "required": [
            "data structures",
            "algorithms",
            "oop",
            "git",
            "problem solving"
        ],

        "bonus": [
            "system design",
            "design patterns",
            "multithreading",
            "linux",
            "cloud computing"
        ]
    },

    # =========================================================
    # SYSTEM ADMIN
    # =========================================================

    "System Administrator": {

        "required": [
            "linux",
            "networking",
            "server management",
            "shell scripting",
            "windows server"
        ],

        "bonus": [
            "aws",
            "virtualization",
            "docker",
            "backup systems",
            "security"
        ]
    }
}


# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_resume_text(uploaded_file):

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            extracted_text = page.extract_text()

            if extracted_text:
                text += extracted_text + " "

    return text.lower()


# ==========================================
# SKILL EXTRACTION
# ==========================================

def extract_skills(resume_text, skills):

    matched_skills = []

    for skill in skills:

        # EXACT WORD MATCH REGEX
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, resume_text):
            matched_skills.append(skill)

    return matched_skills


# ==========================================
# ATS SCORE CALCULATION
# ==========================================

def calculate_ats_score(resume_text, role_data):

    required_skills = role_data["required"]
    bonus_skills = role_data["bonus"]

    matched_required = extract_skills(
        resume_text,
        required_skills
    )

    matched_bonus = extract_skills(
        resume_text,
        bonus_skills
    )

    # REQUIRED SKILLS = 80%
    required_score = (
        len(matched_required) / len(required_skills)
    ) * 80

    # BONUS SKILLS = 20%
    bonus_score = (
        len(matched_bonus) / len(bonus_skills)
    ) * 20

    total_score = round(
        required_score + bonus_score,
        2
    )

    missing_skills = list(
        set(required_skills) - set(matched_required)
    )

    return {
        "score": total_score,
        "matched_required": matched_required,
        "matched_bonus": matched_bonus,
        "missing_skills": missing_skills
    }


# ==========================================
# FILE UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)


# ==========================================
# ROLE SELECTION
# ==========================================

selected_role = st.selectbox(
    "Select Job Role",
    list(TECH_ROLES.keys())
)


# ==========================================
# ANALYZE BUTTON
# ==========================================

if st.button("Analyze Resume"):

    if uploaded_file is None:

        st.warning("Please upload a resume.")

    else:

        # Extract Resume Text
        resume_text = extract_resume_text(uploaded_file)

        # Calculate ATS Score
        result = calculate_ats_score(
            resume_text,
            TECH_ROLES[selected_role]
        )

        # ==========================================
        # SCORE SECTION
        # ==========================================

        st.subheader("ATS Resume Score")

        st.progress(int(result["score"]))

        st.metric(
            label="Match Score",
            value=f"{result['score']}%"
        )

        # ==========================================
        # COLUMNS
        # ==========================================

        col1, col2 = st.columns(2)

        # MATCHED SKILLS
        with col1:

            st.success("Matched Skills")

            st.write("### Required Skills")

            if result["matched_required"]:

                for skill in result["matched_required"]:
                    st.write(f"✅ {skill}")

            else:
                st.write("No required skills found.")

            st.write("### Bonus Skills")

            if result["matched_bonus"]:

                for skill in result["matched_bonus"]:
                    st.write(f"⭐ {skill}")

            else:
                st.write("No bonus skills found.")

        # MISSING SKILLS
        with col2:

            st.error("Missing Skills")

            if result["missing_skills"]:

                for skill in result["missing_skills"]:
                    st.write(f"❌ {skill}")

            else:
                st.write("No missing skills.")

        # ==========================================
        # FINAL FEEDBACK
        # ==========================================

        st.subheader("Resume Feedback")

        score = result["score"]

        if score >= 85:
            st.success("Excellent Resume Match!")

        elif score >= 65:
            st.info("Good Resume Match. Add more relevant skills to improve.")

        else:
            st.warning("Low ATS Match. Consider adding more relevant skills and projects.")