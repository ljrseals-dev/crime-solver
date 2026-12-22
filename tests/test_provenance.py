from src.audit.provenance_ledger import ProvenanceLedger


def test_ledger_chain_verifies(tmp_path):
    ledger = ProvenanceLedger(tmp_path / "prov.jsonl")
    ledger.append("obs", {"a": 1})
    ledger.append("fix", {"b": 2})
    assert ledger.verify() is True
