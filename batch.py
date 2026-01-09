import argparse
import time
import random
from pathlib import Path
from urllib.parse import urlparse
from core import generate_from_category, generate_from_owasp
from preview import preview_dork
from exporter import export_json

def parse_args():
    parser = argparse.ArgumentParser(
        description="DorkGen Batch Recon Engine"
    )

    parser.add_argument(
        "-t", "--targets",
        required=True,
        help="Archivo con dominios (uno por línea)"
    )

    parser.add_argument(
        "--category",
        help="Categoría de dorks"
    )

    parser.add_argument(
        "--owasp",
        help="Perfil OWASP"
    )

    parser.add_argument(
        "-o", "--output",
        default="results.json",
        help="Archivo de salida"
    )

    parser.add_argument(
        "--delay",
        type=int,
        default=2,
        help="Delay entre búsquedas (segundos)"
    )

    return parser.parse_args()

def load_targets(path):
    with open(path, encoding="utf-8") as f:
        return [
            line.strip()
            for line in f
            if line.strip() and not line.startswith("#")
        ]

def generate_tasks(targets, category=None, owasp=None):
    tasks = []

    for target in targets:
        if category:
            dorks = generate_from_category(category, site=target)
        else:
            domain = normalize_domain(target)
            dorks = generate_from_owasp(owasp, site=domain)

        for dork in dorks:
            tasks.append({
                "target": target,
                "dork": dork
            })

    return tasks

def run_batch(tasks, delay=0):
    results = []

    for t in tasks:
        dork = t["dork"]
        print(f"[+] {t['target']} → {dork}")

        findings = preview_dork(dork)

        if findings:
            results.append({
                "target": t["target"],
                "dork": dork,
                "findings": findings
            })

        if delay:
            time.sleep(delay)

    return results
        
def calculate_risk(findings):
    if not findings:
        return "none"

    scores = [f.get("score", 1) for f in findings]
    max_score = max(scores)

    if max_score >= 3:
        return "high"
    if max_score == 2:
        return "medium"
    return "low"


NOISY_PATTERNS = ["json", "log", "yml"]

def is_noisy(dork):
    return any(p in dork for p in NOISY_PATTERNS)

def score_finding(f):
    text = (f.get("title", "") + f.get("snippet", "")).lower()

    if "@gmail.com" in text or "@hotmail.com" in text or "@outlook.com" in text:
        return 3  

    if "cv" in text or "curriculum" in text or "resume" in text:
        return 2  

    if "tel:" in text or "phone" in text:
        return 2

    return 1  



def normalize_output(results):
    all_findings = []

    for r in results:
        for f in r.get("findings",[]):
            all_findings.append(f)
    if not all_findings:
        return {"total_findings": 0,
                "risk":"none",
                "findings":[]
            }
        
    return {
        "total_findings": len(all_findings),
        "risk": calculate_risk(all_findings),
        "findings": all_findings
    }



def normalize_domain(target):
    parsed = urlparse(target)
    return parsed.netloc if parsed.netloc else target

def main():
    args = parse_args()

    if not args.category and not args.owasp:
        raise SystemExit("Debes usar --category o --owasp")

    targets = load_targets(args.targets)
    tasks = generate_tasks(
        targets,
        category=args.category,
        owasp=args.owasp
    )

    raw_results = run_batch(tasks, args.delay) 
    
    output = normalize_output(raw_results)

    export_json(args.output, output)

    print(f"\n[✓] Resultados guardados en {args.output}")

if __name__ == "__main__":
    main()
