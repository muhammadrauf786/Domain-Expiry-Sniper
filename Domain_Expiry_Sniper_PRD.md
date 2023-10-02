# Product Requirements Document (PRD)

**Project Title:** Domain Expiry Sniper
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Domain Flippers, SEO Agencies.

## 1. Executive Summary & Objective
Great domain names drop every day. The "Domain Expiry Sniper" scrapes "Pending Delete" lists from domain auction sites. It uses AI to evaluate the brandability of the domain (e.g., `aifitness.com` is good, `xyztx123.com` is bad) and uses the Moz/Ahrefs API to check its backlink profile, outputting the top 5 domains to snipe today.

## 2. Core Features & Capabilities
- **List Parsing:** Downloads and parses massive `.txt` or `.csv` files of daily dropping domains.
- **Brandability Scoring:** The LLM is given 500 domains and asked to return only the 10 that contain dictionary words or sound like modern SaaS startups.
- **SEO Validation:** Pings a free SEO API to verify if the domain has a Domain Authority > 10.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Data Filtering & AI Scoring.
- **Dependencies:** `pandas`, `requests`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Domain_Expiry_Sniper/
├── Domain_Expiry_Sniper_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── list_fetcher.py
│   ├── brand_ai_scorer.py
│   └── seo_validator.py
└── tests/
    ├── __init__.py
    └── test_domains.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Growth/Flipping" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Domain Expiry Sniper repo`.
  - **Commit 2:** Message: `Add Pandas processing for massive domain drop lists`.
  - **Commit 3:** Message: `Integrate LLM brandability scoring and SEO API validation`.

## 5. Security & Edge Cases
- **Token Optimization:** Sending 100,000 domains to OpenAI will cost thousands of dollars. The script MUST use basic Python heuristics first (e.g., dropping domains > 12 characters, dropping domains with numbers/hyphens) to reduce the list to ~500 *before* sending it to the LLM.
