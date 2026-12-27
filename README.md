# Domain Expiry Sniper: Filtering Sketch

A Python sketch of expired domain shortlisting: heuristic filtering before model tokens, brandability scoring, and a final snipe list.

Write-up with honest limits: https://muhammadrauf.com/domain-expiry-sniper-pending-delete-domains/

## Honest scope first

This is a filtering sketch, not a sniper. The funnel outline is sound. Real lists, real authority evidence, history, and timing need building.

- The list never arrives: the list URL is accepted and ignored, no download or text and CSV parsing exists, and eight invented domains repeated one hundred times stand in for the market, unlabelled in terminal output.
- Three survivors: label twelve characters or fewer, no hyphen, no digit, dot com, dot io, or dot co only. No dictionary segmentation, pronounceability, trademark, profanity, niche, or comparable sales check, and the five hundred cap silently discards the rest.
- Domain Authority is thirty minus length: no Moz, Ahrefs, or backlink API is called, shorter strings score higher, every mock survivor clears the threshold, and SNIPE IMMEDIATELY is arithmetic, not evidence.
- Two model calls, the first thrown away: the top ten reply is ignored and an empty list returned, so the corrected top five prompt only runs when the first call raises, and then only over the first one hundred and fifty candidates.
- Unvalidated picks: returned names are never checked against candidates, so hallucinated, duplicate, or rejected domains flow into the final list. Domain strings can prompt inject, hardcoded older model, no timeout or cost cap.
- Mock looks like a market: substring ai or brand fallback, invented DA, no mock label in output, no export, provenance, alert, or meaningful exit codes. Client construction can raise before the fallback.
- No due diligence: pending delete status, drop date, registrar, auction price, archive history, prior use, index status, spam signals, and trademark risk are all absent.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly and nothing is backdated.

## What is in the code

- List fetcher with heuristic filter and deduplication over mock domains.
- Brand scorer with substring mock and model prompts.
- SEO validator entry point with deterministic mock DA and terminal snipe list.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Domain-Expiry-Sniper.git
cd Domain-Expiry-Sniper
pip install -r requirements.txt
python -m src.seo_validator --list "https://example.com/pending-delete.txt"
```

Treat output as a sketch only. Never bid from it without checking status, history, link profile, trademark, and price yourself.

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

No environment example or boot time validation is committed. Use placeholders only in documentation, never a real secret or key.

## Testing

One test checks the heuristic negative rules on mock data. Before real use, add tests for list parsing, heuristic boundaries, missing key, provider failure, hallucinated picks, and DA evidence absence. Pytest must be added to requirements first.

Dependencies, drop lists, SEO APIs, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Real ingestion with provenance, status, drop time, registrar, price.
2. Configurable counted heuristics with trademark and pronounceability screens.
3. Real authority evidence or none, archive history, index and spam checks.
4. One validated model call, scored picks with reasons, cost capped.
5. Timestamped shortlist export with evidence and walk away price.
6. Backorder or auction action layer, alerts, exit codes.
7. Pin dependencies, add pytest, test the branches that matter.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample domain lists only in issues and tests, never real keys.

## License

MIT, see [LICENSE](LICENSE).
