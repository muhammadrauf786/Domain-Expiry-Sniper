import requests
import argparse
from src.list_fetcher import ListFetcher
from src.brand_ai_scorer import BrandAIScorer

class SeoValidator:
    def check_da(self, domain):
        # Mocking an SEO API (like Moz or Ahrefs)
        # In reality, this would be an API call requiring a key
        print(f"Checking DA for {domain}...")
        
        # Deterministic mock based on domain length just for demo
        da = max(1, 30 - len(domain)) 
        return da

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", type=str, default="http://mock.example.com/pending_delete.txt")
    args = parser.parse_args()

    fetcher = ListFetcher(args.list)
    candidates = fetcher.fetch_and_filter()
    
    if not candidates:
        print("No candidates passed the heuristic filter.")
        return
        
    scorer = BrandAIScorer()
    top_brands = scorer.get_top_brands(candidates)
    
    if not top_brands:
        print("LLM returned no brandable domains.")
        return
        
    validator = SeoValidator()
    
    print("\n--- FINAL DOMAIN SNIPE LIST ---")
    results = []
    for domain in top_brands:
        da = validator.check_da(domain)
        results.append((domain, da))
        
    # Sort by DA
    results.sort(key=lambda x: x[1], reverse=True)
    
    for domain, da in results:
        recommendation = "SNIPE IMMEDIATELY" if da > 10 else "Consider"
        print(f"Domain: {domain.ljust(20)} | DA: {str(da).ljust(5)} | {recommendation}")

if __name__ == "__main__":
    main()
