"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Thresholds follow section 2 of audit_plan.md. Each flag is a candidate for T4.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_SAMPLE = 5
CODES = ("E2", "E3", "E6")


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes, peers=()):
        self.peers = peers
        self.by_class = {}
        self._ground = {}
        self._inside = {}
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_class.setdefault(box["label"], []).append(box)
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = id(box)
        if key not in self._inside:
            self._inside[key] = self._points_in(box)
        return self._inside[key]

    def _points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        key = id(box)
        if key not in self._ground:
            self._ground[key] = self._ground_z(box)
        return self._ground[key]

    def _ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """So từng class với mốc VF và mặt đường đo được từ LiDAR."""
    threshold = 0.20
    evidence = {}
    flag = False
    for cls, reference in REF_BASE.items():
        boxes = [box for box in lot if box["label"] == cls]
        if not boxes:
            continue
        key = cls.lower()
        evidence[f"n_{key}"] = len(boxes)
        if len(boxes) < MIN_SAMPLE:
            continue

        median_base = statistics.median(base(box) for box in boxes)
        delta_ref = median_base - reference
        evidence[f"median_base_{key}"] = round(median_base, 3)
        evidence[f"ref_{key}"] = reference
        evidence[f"delta_ref_{key}"] = round(delta_ref, 3)

        # Tính chênh lệch ngay tại từng box trước khi lấy trung vị.
        gaps = []
        for box in boxes:
            ground = ctx.ground_z(box)
            if ground is not None:
                gaps.append(base(box) - ground)
        evidence[f"n_ground_{key}"] = len(gaps)
        delta_ground = statistics.median(gaps) if len(gaps) >= MIN_SAMPLE else None
        evidence[f"delta_ground_{key}"] = (
            round(delta_ground, 3) if delta_ground is not None else None
        )

        # Một trong hai chỉ số vượt ngưỡng thì ghi lý do để kiểm tra ở T4.
        reasons = []
        if abs(delta_ref) > threshold + 1e-12:
            reasons.append("REF_BASE")
        if delta_ground is not None and abs(delta_ground) > threshold + 1e-12:
            reasons.append("ground_z")
        if reasons:
            evidence[f"trigger_{key}"] = reasons
            flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def size_stats(group):
    cls = group[0]["label"]
    medians = {k: statistics.median(b[k] for b in group) for k in "lwh"}
    inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls]))
                 for b in group)
    return {"n": len(group), "median": medians, "inside": inside, "share": inside / len(group)}


def batch_rule_size(lot, ctx):
    """Compare the same class across lots. Each eligible peer lot gets one vote."""
    evidence = {}
    flagged = []
    for cls, group in ctx.by_class.items():
        stats = size_stats(group)
        peers = [p[cls]["median"] for p in ctx.peers if cls in p and p[cls]["n"] >= MIN_SAMPLE]
        reference = {}
        if peers:
            reference = {k: statistics.median(p[k] for p in peers) for k in "lwh"}
        elif cls == "Car":
            reference = {"l": 4.42, "w": 1.80, "h": 1.55}
        changes = {k: stats["median"][k] / v - 1 for k, v in reference.items()}
        triggers = []
        if len(group) >= MIN_SAMPLE:
            if stats["share"] < 0.75:
                triggers.append("inside_table_4_3")
            triggers.extend(k for k, diff in changes.items() if abs(diff) > 0.12 + 1e-12)
        if triggers:
            flagged.append(cls)
        evidence[cls] = {**stats, "share": round(stats["share"], 4),
                         "n_peers": len(peers), "reference": reference,
                         "relative_change": {k: round(v, 4) for k, v in changes.items()},
                         "triggers": triggers}
    evidence["flagged_classes"] = flagged
    return {"flag": bool(flagged), "type": "L-SIZE" if flagged else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Use signed LiDAR centroid minus box center in the original x/y axes."""
    evidence = {}
    flagged = []
    for cls, group in ctx.by_class.items():
        offsets = []
        for box in group:
            points = ctx.points_in(box)
            if len(points) >= 10:
                cx, cy = points[:, :2].mean(axis=0, dtype=np.float64)
                offsets.append((float(cx) - box["x"], float(cy) - box["y"]))
        row = {"n": len(group), "n_valid": len(offsets)}
        if offsets:
            dx, dy = (statistics.median(axis) for axis in zip(*offsets))
            distance = math.hypot(dx, dy)
            row.update(dx=round(dx, 4), dy=round(dy, 4), norm=round(distance, 4))
            if len(offsets) >= MIN_SAMPLE and distance > 0.25:
                flagged.append(cls)
        evidence[cls] = row
    evidence["flagged_classes"] = flagged
    return {"flag": bool(flagged), "type": "L-XY" if flagged else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Use the nearest Car in the same frame as a proxy for travel direction."""
    cyclists = ctx.by_class.get("Cyclist", [])
    pairs = reversed_count = 0
    candidates = {}
    for bike in cyclists:
        cars = [b for b in ctx.neighbors(bike, 8.0) if b["label"] == "Car"]
        if not cars:
            continue
        car = min(cars, key=lambda b: math.hypot(b["x"] - bike["x"], b["y"] - bike["y"]))
        angle = abs(math.remainder(bike["yaw"] - car["yaw"], math.tau))
        pairs += 1
        if angle > math.radians(135):
            reversed_count += 1
            frame = bike["frame"]
            if math.hypot(bike["x"], bike["y"]) < 30 and len(ctx.points_in(bike)) >= 10:
                candidate = {"frame": frame, "box_id": bike["box_id"], "car": car["box_id"],
                             "angle_deg": round(math.degrees(angle), 2)}
                if frame not in candidates or candidate["angle_deg"] > candidates[frame]["angle_deg"]:
                    candidates[frame] = candidate
    share = reversed_count / pairs if pairs else None
    flag = pairs >= MIN_SAMPLE and share > 0.35
    evidence = {"n_cyclists": len(cyclists), "n_pairs": pairs, "n_reversed": reversed_count,
                "share": round(share, 4) if pairs else None, "camera_checks_required": 2 if flag else 0}
    if flag:
        evidence["camera_candidates"] = sorted(
            candidates.values(), key=lambda row: row["angle_deg"], reverse=True
        )[:3]
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        stats = size_stats(group)
        rows.append((name, cls, len(group), *(round(stats["median"][k], 2) for k in "lwh"),
                     round(stats["share"], 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def error_rates(ctx, flags):
    # A box can have several codes. Count each (frame, box_id) once per code.
    hits = {}
    for _, frame, box_id, cls, code, _ in flags:
        hits.setdefault((cls, code), set()).add((frame, box_id))
    rates = {}
    for cls, group in ctx.by_class.items():
        counts = {code: len(hits.get((cls, code), ())) for code in CODES}
        rates[cls] = {"n": len(group), "counts": counts,
                      "rates": {code: n / len(group) for code, n in counts.items()}}
    return rates


def add_peer_medians(name, measurements):
    """Compare each lot with other eligible lots, omitting missing estimates."""
    current = measurements[name]
    peers = [rules for other, rules in measurements.items() if other != name]
    yaw = current["batch_rule_yaw"]["evidence"]
    yaw_peers = [rules["batch_rule_yaw"]["evidence"] for rules in peers]
    shares = [row["share"] for row in yaw_peers if row["n_pairs"] >= MIN_SAMPLE]
    if shares:
        yaw["peer_median_share"] = round(statistics.median(shares), 4)

    for cls in SIZES:
        key = "delta_ground_" + cls.lower()
        ground = current["batch_rule_base"]["evidence"]
        values = [rules["batch_rule_base"]["evidence"].get(key) for rules in peers]
        valid = [v for v in values if v is not None]
        if valid and key in ground:
            ground["peer_median_" + key] = round(statistics.median(valid), 4)

        xy = current["batch_rule_xy"]["evidence"]
        offsets = [rules["batch_rule_xy"]["evidence"].get(cls, {}) for rules in peers]
        valid_xy = [v for v in offsets if v.get("n_valid", 0) >= MIN_SAMPLE]
        if valid_xy and cls in xy:
            xy[cls]["peer_median"] = {
                k: round(statistics.median(v[k] for v in valid_xy), 4) for k in ("dx", "dy", "norm")
            }


def compare_rates(name, all_rates, results):
    """Attach rate evidence to the corresponding rule, without duplicate lot alerts."""
    for cls, row in all_rates[name].items():
        peers = [other[cls] for key, other in all_rates.items()
                 if key != name and cls in other and other[cls]["n"] >= MIN_SAMPLE]
        row["peer_median"] = {}
        for code in CODES:
            if not peers:
                continue
            peer = statistics.median(p["rates"][code] for p in peers)
            row["peer_median"][code] = round(peer, 4)
            rate = row["rates"][code]
            if (code == "E6" or row["n"] < MIN_SAMPLE or rate <= 0.30
                    or rate - peer < 0.20 - 1e-12):
                continue
            rule, kind = {"E2": ("batch_rule_base", "L-Z"), "E3": ("batch_rule_size", "L-SIZE")}[code]
            result = results[rule]
            result.update(flag=True, type=kind)
            result["evidence"].setdefault("rate_alerts", {})[cls] = {
                "code": code, "share": round(rate, 4), "peer_median": round(peer, 4)}
    return {cls: {**row, "rates": {k: round(v, 4) for k, v in row["rates"].items()}}
            for cls, row in all_rates[name].items()}


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    boxes_by_lot = {name: read_lot(path) for name, (_, path) in lots.items()}
    sizes = {}
    for name, boxes in boxes_by_lot.items():
        sizes[name] = {}
        for cls in SIZES:
            group = [b for b in boxes if b["label"] == cls]
            if group:
                sizes[name][cls] = size_stats(group)

    measurements, rates = {}, {}
    for name, boxes in boxes_by_lot.items():
        ctx = LotContext(lots[name][0], boxes, [s for key, s in sizes.items() if key != name])
        lot_flags = []
        for box in boxes:
            for rule_name, rule in box_rules:
                lot_flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                                 for code in rule(box, ctx))
        flags.extend(lot_flags)
        rates[name] = error_rates(ctx, lot_flags)
        measurements[name] = {key: rule(boxes, ctx) for key, rule in lot_rules}
        table.extend(class_table(name, boxes))

    for name, results in measurements.items():
        add_peer_medians(name, measurements)
        code_stats = compare_rates(name, rates, results)
        entries, below_threshold = [], {}
        for rule_name, result in results.items():
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result["flag"]:
                entries.append({"lot": name, "rule": rule_name, **result})
            else:
                below_threshold[rule_name] = result["evidence"]
        if not entries:
            entries.append({"lot": name, "flag": False, "type": "L-NONE", "evidence": {}})
        # Retain full statistics once per lot, including measurements below the threshold.
        entries[0]["evidence"]["code_stats"] = code_stats
        entries[0]["evidence"]["below_threshold"] = below_threshold
        report.extend(entries)
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
