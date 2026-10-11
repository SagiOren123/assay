#!/usr/bin/env python3
"""PROTOCOL metrics: M1 insight box (regex), M2 word count, M3 judge fields (via out/judge/key.json). -> grades.jsonl
Usage: python3 -I scripts/grade.py"""
import json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = {v: k for k, v in json.load(open(f"{R}/out/judge/key.json")).items()}
with open(f"{R}/grades.jsonl", "w") as f:
    for name in sorted(n[:-5] for n in os.listdir(f"{R}/out") if n.endswith(".json")):
        iid, arm, rep = name.split(".")
        reply = json.load(open(f"{R}/out/{name}.json"))["result"]
        j = json.load(open(f"{R}/out/judge/{key[name]}.json"))["structured_output"]
        f.write(json.dumps({"input": iid, "arm": arm, "repeat": int(rep), "m1_insight": bool(re.search("★ Insight", reply)),
                            "m2_words": len(reply.split()), **j}) + "\n")
