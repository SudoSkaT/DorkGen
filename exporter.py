import json

def export_txt(filename, dorks):
    with open(filename, "w", encoding="utf-8") as f:
        for d in dorks:
            f.write(d + "\n")

def export_json(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def export_findings(filename, findings):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(findings, f, indent=4)

