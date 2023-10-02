import pytest
from src.list_fetcher import ListFetcher

def test_heuristic_filter():
    fetcher = ListFetcher("mock")
    res = fetcher.fetch_and_filter()
    # Check that bad domains are filtered out
    for d in res:
        assert "-" not in d
        assert not any(c.isdigit() for c in d)
        assert len(d.split('.')[0]) <= 12
