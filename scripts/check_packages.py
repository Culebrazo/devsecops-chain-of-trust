import difflib, re, sys
KNOWN = {"requests", "flask", "django", "numpy", "pandas", "urllib3", "setuptools", "pip"}
names = []
for line in open(sys.argv[1]):
    line = line.split("#", 1)[0].strip()
    if not line or line.startswith((".", "-", "http", "git")):
        continue
    names.append(re.split(r"[=<>!~;\[ ]", line, maxsplit=1)[0].lower().replace("_", "-"))
bad = []
for n in names:
    if n in KNOWN:
        continue
    for k in KNOWN:
        if difflib.SequenceMatcher(None, n, k).ratio() >= 0.85:
            bad.append(f"{n} looks like a typosquat of {k}")
if bad:
    print("\n".join(bad))
    sys.exit(1)
print("package names ok:", ", ".join(names))
