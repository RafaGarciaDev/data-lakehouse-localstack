import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from lakehouse import bronze_layer, silver_layer, gold_layer, load_raw

RAW = [
    {"id": "E1", "category": "electronics", "value": "100.0", "region": "sp", "event_date": "2026-03-01"},
    {"id": "E2", "category": "electronics", "value": "200.0", "region": "rj", "event_date": "2026-03-01"},
    {"id": "", "category": "food", "value": None, "region": "mg", "event_date": "2026-03-01"},  # Invalid
]

def test_bronze_adds_metadata():
    bronze = bronze_layer(RAW)
    assert all(r["_layer"] == "bronze" for r in bronze)
    assert all("_ingested_at" in r for r in bronze)

def test_bronze_keeps_all_records():
    bronze = bronze_layer(RAW)
    assert len(bronze) == len(RAW)

def test_silver_removes_invalid():
    bronze = bronze_layer(RAW)
    silver = silver_layer(bronze)
    assert len(silver) == 2  # Invalid record removed

def test_silver_uppercases_category():
    bronze = bronze_layer(RAW[:1])
    silver = silver_layer(bronze)
    assert silver[0]["category"] == "ELECTRONICS"

def test_gold_aggregates_by_category_region():
    bronze = bronze_layer(RAW[:2])
    silver = silver_layer(bronze)
    gold = gold_layer(silver)
    assert len(gold) == 2  # SP and RJ

def test_load_raw_not_empty():
    assert len(load_raw()) > 0
