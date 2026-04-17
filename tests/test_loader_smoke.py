from postgres_ie_similarity_search.loaders.arxiv_loader import normalize_record


def test_normalize_record_maps_expected_fields():
    record = {
        "id": "1234.5678",
        "submitter": "Alice",
        "authors": "Alice, Bob",
        "title": "Sample Paper",
        "comments": "v1",
        "journal-ref": "Test Journal",
        "doi": "10.1000/test",
        "report-no": "RPT-1",
        "categories": "cs.AI",
        "license": "cc-by",
        "abstract": "This is a test abstract.",
        "versions": [{"version": "v1"}],
        "update_date": "2024-01-01",
        "authors_parsed": [["Alice", "", "Smith"]],
    }

    row = normalize_record(record)

    assert row[0] == "1234.5678"
    assert row[3] == "Sample Paper"
    assert row[8] == "cs.AI"
    assert row[10] == "This is a test abstract."
    assert row[14] is None