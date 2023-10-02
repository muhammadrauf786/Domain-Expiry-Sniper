# Domain Expiry Sniper

A Growth/Flipping automation tool that analyzes massive lists of dropping or "Pending Delete" domains. It intelligently filters the list locally to save API tokens, uses an LLM to evaluate the remaining domains for "SaaS brandability", and checks their Domain Authority (DA) to find high-value targets.

## Features
- **Heuristic Token Optimization:** Sending 100,000 daily dropping domains to OpenAI is prohibitively expensive. The script first uses Pandas and Regex to strip domains with numbers, hyphens, or excessive length, narrowing the list to ~500 candidates.
- **Brandability AI:** Uses an LLM acting as a branding agent to select the top 10 most memorable, dictionary-word, or SaaS-sounding domains.
- **SEO Validation:** Pings an SEO API to check backlink profiles/Domain Authority (DA).

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.seo_validator
```
