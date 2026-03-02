import json, os, datetime

MOCK_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/raw_events.json")
STAGE_DIR = "/tmp/lakehouse"

def load_raw() -> list:
    with open(MOCK_PATH) as f:
        return json.load(f)["events"]

def bronze_layer(events: list) -> list:
    """Camada Bronze: ingestão bruta com metadados."""
    return [{
        **e,
        "_layer": "bronze",
        "_ingested_at": datetime.datetime.now().isoformat(),
        "_source": "mock_events"
    } for e in events]

def silver_layer(bronze: list) -> list:
    """Camada Silver: limpeza e normalização."""
    result = []
    for r in bronze:
        if not r.get("id") or not r.get("value"):
            continue  # Remove registros inválidos
        result.append({
            "id": r["id"],
            "category": r.get("category", "UNKNOWN").upper(),
            "value": round(float(r["value"]), 2),
            "region": r.get("region", "BR").upper(),
            "event_date": r.get("event_date"),
            "_layer": "silver",
            "_processed_at": datetime.datetime.now().isoformat()
        })
    return result

def gold_layer(silver: list) -> list:
    """Camada Gold: agregações para consumo analítico."""
    from collections import defaultdict
    agg = defaultdict(lambda: {"total_value": 0, "count": 0})

    for r in silver:
        key = (r["category"], r["region"])
        agg[key]["total_value"] += r["value"]
        agg[key]["count"] += 1

    result = []
    for (category, region), stats in agg.items():
        result.append({
            "category": category,
            "region": region,
            "total_value": round(stats["total_value"], 2),
            "record_count": stats["count"],
            "avg_value": round(stats["total_value"] / stats["count"], 2),
            "_layer": "gold",
            "_aggregated_at": datetime.datetime.now().isoformat()
        })
    return result

def save_layer(data: list, layer: str) -> str:
    os.makedirs(STAGE_DIR, exist_ok=True)
    path = os.path.join(STAGE_DIR, f"{layer}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"💾 {layer.upper()} salvo: {len(data)} registros → {path}")
    print(f"   ☁️  Simulado upload → LocalStack S3: s3://datalake/{layer}/")
    return path

def run():
    print("🏗️  Iniciando Data Lakehouse (Bronze → Silver → Gold)...\n")
    raw = load_raw()
    bronze = bronze_layer(raw)
    save_layer(bronze, "bronze")

    silver = silver_layer(bronze)
    save_layer(silver, "silver")

    gold = gold_layer(silver)
    save_layer(gold, "gold")

    print(f"\n✅ Lakehouse completo! Bronze: {len(bronze)} | Silver: {len(silver)} | Gold: {len(gold)} agregações")
    return bronze, silver, gold

if __name__ == "__main__":
    run()
