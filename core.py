from categories import CATEGORIES
from owasp_profiles import OWASP_PROFILES

def build_dork(operator, pattern, site=None):
    if operator in ["filetype", "ext"]:
        dork = f"{operator}:{pattern}"
    else:
        dork = f'"{pattern}"'

    if site:
        dork = f"site:{site} {dork}"

    return dork


def generate_from_category(category, site=None):
    cat = CATEGORIES[category]
    dorks = []
    for op in cat["operators"]:
        for pat in cat["patterns"]:
            dorks.append(build_dork(op, pat, site))
    return dorks

def generate_from_owasp(profile, site=None):
    dorks = []
    for category in OWASP_PROFILES[profile]:
        dorks.extend(generate_from_category(category, site))
    return sorted(set(dorks))
