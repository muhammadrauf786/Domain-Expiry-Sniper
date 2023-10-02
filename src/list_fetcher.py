import pandas as pd
import re

class ListFetcher:
    def __init__(self, url):
        self.url = url

    def fetch_and_filter(self):
        print("Fetching massive domain list...")
        # Mock massive list of domains
        # In reality, this would download a daily .txt from Pool.com or similar
        mock_domains = [
            "aifitness.com",
            "xyztx123.com",
            "super-cool-startup.net",
            "cryptoai.io",
            "number1best.com",
            "thisistoolongofadomain.org",
            "brandable.co",
            "junk99.com"
        ] * 100 # Simulate large list
        
        df = pd.DataFrame({"domain": mock_domains})
        
        print(f"Original list size: {len(df)}")
        
        # Token Optimization: Heuristics to reduce list before LLM
        # 1. No hyphens
        # 2. No numbers
        # 3. Length <= 12 characters
        # 4. Only .com, .io, .co (optional, but good for brandability)
        
        def is_good_candidate(domain):
            name = domain.split('.')[0]
            if len(name) > 12: return False
            if '-' in name: return False
            if bool(re.search(r'\d', name)): return False
            if not domain.endswith(('.com', '.io', '.co')): return False
            return True
            
        filtered = df[df['domain'].apply(is_good_candidate)].copy()
        
        # Deduplicate
        filtered = filtered.drop_duplicates()
        
        print(f"Filtered list size: {len(filtered)}")
        
        # Limit to top 500 for LLM
        return filtered['domain'].tolist()[:500]
