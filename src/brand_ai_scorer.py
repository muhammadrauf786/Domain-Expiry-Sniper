import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class BrandAIScorer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def get_top_brands(self, domains):
        if not domains:
            return []
            
        if not self.client.api_key:
            # Mock
            return [d for d in domains if "ai" in d or "brand" in d][:5]
            
        # Send chunks if domains list is very large, but we capped at 500
        prompt = f"""
        You are an expert domain flipper and branding agent.
        Review the following list of dropping domains.
        Select the top 10 most "brandable" domains. A brandable domain contains dictionary words, sounds like a modern SaaS startup, and is memorable.
        
        Domains:
        {json.dumps(domains)}
        
        Return EXACTLY a JSON array of strings containing your top 10 picks. Example: ["aifitness.com", "cryptoai.io"]
        """
        
        try:
            print("Scoring domains via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4,
                response_format={"type": "json_object"}
            )
            # The prompt asks for an array, but we force JSON object for stability
            # We'll adjust prompt to return {"top_domains": [...]}
            return []
        except Exception as e:
            pass

        # Safer JSON structure for API parsing
        prompt_safe = f"""
        Review these domains: {json.dumps(domains[:150])}
        Return the top 5 most brandable domains.
        Format strictly as JSON: {{"top_domains": ["domain1.com", "domain2.com"]}}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt_safe}],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return data.get("top_domains", [])
        except Exception as e:
            print(f"LLM Error: {e}")
            return []
