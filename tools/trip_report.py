#!/usr/bin/env python3
"""Build an anonymised trip data file for a blog post from TeslaMate data.

Input:
  * a Grafana snapshot JSON of the "Resumo de Viagens" dashboard
    (GET /api/snapshots/<key>), which embeds the drives and charges tables;
  * a trip config (tools/trips/<trip>.json) that says which drives and
    charging sessions belong to the trip and what *public* label each leg
    and stop gets.

Drives and charging sessions are referenced in the config by their position
in the export (1 = the earliest drive or charge in the snapshot's time range),
never by TeslaMate database IDs, so the config, which lives in a public repo,
holds nothing that maps back to TeslaMate. Keep the export window private and
start it at (or just before) the trip, so positions stay small and stable.

Output: a JSON file (read at build time by plugins/trip_charts.py) with
per-leg and per-charge aggregates only. Nothing from the raw data that is not
explicitly mapped in the config (IDs, addresses, geofence names, coordinates,
timestamps) is ever written out. Times are kept only as relative minutes.

Never commit the snapshot or any raw export; delete it after use.

Usage:
  python3 tools/trip_report.py SNAPSHOT.json tools/trips/<trip>.json \
      data/trips/<trip>.json
"""

import json
import sys

DRIVES_PANEL_FIELDS = {"start_date_ts", "Distância", "Duração", "SoC Inicial", "SoC Final",
                       "Temp. Média", "Consumo"}
CHARGES_PANEL_FIELDS = {"start_date_ts", "Energia", "Duração", "Energia", "Custo",
                        "SoC Inicial", "SoC Final"}


def panel_rows(snapshot, required):
    """Return the rows of the first snapshot panel that has all `required` fields."""
    for element in snapshot["dashboard"]["elements"].values():
        for query in element["spec"]["data"]["spec"]["queries"]:
            for frame in query["spec"]["query"]["spec"].get("snapshot", []):
                names = [f["name"] for f in frame["schema"]["fields"]]
                if required <= set(names):
                    return [dict(zip(names, row)) for row in zip(*frame["data"]["values"])]
    raise SystemExit(f"No panel with fields {sorted(required)} in snapshot")


def by_position(rows):
    """Index rows 1..n in chronological order (position in the export, not a DB ID)."""
    ordered = sorted(rows, key=lambda r: r["start_date_ts"])
    return {i: r for i, r in enumerate(ordered, start=1)}


def build(snapshot, config):
    drives = by_position(panel_rows(snapshot, DRIVES_PANEL_FIELDS))
    charges = by_position(panel_rows(snapshot, CHARGES_PANEL_FIELDS))

    out = {"title": config["title"], "directions": []}
    for direction in config["directions"]:
        legs, stops, soc = [], [], []
        km = 0.0
        for item in direction["sequence"]:
            if item["type"] == "leg":
                rows = [drives[i] for i in item["drives"]]
                dist = sum(r["Distância"] for r in rows)
                minutes = sum(r["Duração"] for r in rows)
                energy = sum(r["Consumo"] for r in rows)
                temp = sum(r["Temp. Média"] * r["Duração"] for r in rows) / minutes
                # Only the leg's start and end: points between the drives of a
                # merged leg would reveal where the car stopped (e.g. overnight).
                soc.append([round(km, 1), rows[0]["SoC Inicial"]])
                km += dist
                soc.append([round(km, 1), rows[-1]["SoC Final"]])
                legs.append({
                    "from": item["from"], "to": item["to"],
                    "km": round(dist, 1),
                    "minutes": minutes,
                    "kmh": round(dist / (minutes / 60), 1),
                    "kwh": round(energy, 2),
                    "kwh100": round(energy / dist * 100, 1),
                    "temp": round(temp, 1),
                    "soc_start": rows[0]["SoC Inicial"],
                    "soc_end": rows[-1]["SoC Final"],
                    "note": item.get("note"),
                })
            elif item["type"] == "charge":
                rows = [charges[i] for i in item["charges"]]
                kwh = sum(r["Energia"] for r in rows)
                cost = sum(r["Custo"] for r in rows)
                stop = {
                    "name": item["name"],
                    "km": round(km, 1),
                    "minutes": sum(r["Duração"] for r in rows),
                    "kwh": round(kwh, 2),
                    "cost": round(cost, 2),
                    "eur_kwh": round(cost / kwh, 3),
                    "soc_start": rows[0]["SoC Inicial"],
                    "soc_end": rows[-1]["SoC Final"],
                }
                stops.append(stop)
                soc.append([round(km, 1), stop["soc_end"]])
        dist = sum(l["km"] for l in legs)
        energy = sum(l["kwh"] for l in legs)
        out["directions"].append({
            "id": direction["id"],
            "name": direction["name"],
            "legs": legs,
            "charges": stops,
            "soc": soc,
            "summary": {
                "km": round(dist, 1),
                "drive_minutes": sum(l["minutes"] for l in legs),
                "charge_minutes": sum(c["minutes"] for c in stops),
                "kwh": round(energy, 1),
                "kwh100": round(energy / dist * 100, 1),
                "charged_kwh": round(sum(c["kwh"] for c in stops), 1),
                "cost": round(sum(c["cost"] for c in stops), 2),
            },
        })

    legs = [l for d in out["directions"] for l in d["legs"]]
    stops = [c for d in out["directions"] for c in d["charges"]]
    dist = sum(l["km"] for l in legs)
    energy = sum(l["kwh"] for l in legs)
    cost = sum(c["cost"] for c in stops)
    charged = sum(c["kwh"] for c in stops)
    out["summary"] = {
        "km": round(dist, 1),
        "kwh": round(energy, 1),
        "kwh100": round(energy / dist * 100, 1),
        "charges": len(stops),
        "charge_minutes": sum(c["minutes"] for c in stops),
        "charged_kwh": round(charged, 1),
        "cost": round(cost, 2),
        "eur_kwh": round(cost / charged, 3),
        "eur_100km": round(cost / dist * 100, 2),
    }
    return out


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        snapshot = json.load(f)
    with open(sys.argv[2], encoding="utf-8") as f:
        config = json.load(f)
    data = build(snapshot, config)
    with open(sys.argv[3], "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(json.dumps(data["summary"], indent=1))
    for d in data["directions"]:
        print(d["id"], json.dumps(d["summary"]))


if __name__ == "__main__":
    main()
