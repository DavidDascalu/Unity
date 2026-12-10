"""Render week 4 posts with the site-design carousel engine."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "engine"))
import carousel as C
P = json.load(open(os.path.join(HERE, "posts.json"), encoding="utf-8"))
for k in (sys.argv[1:] or P):
    C.render(P[k], os.path.join(HERE, "render"), k); print(k)
