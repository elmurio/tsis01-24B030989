"""Translation completeness check (review finding R-05).

Run before every release:
    python docs/evidence/check_i18n.py

Fails (exit code 1) when the kk / ru / en dictionaries in src/js/i18n/ do not
have exactly the same keys, when a value is empty, when a data-i18n key used in
src/index.html is missing from a dictionary, or when a Kazakh/Russian value is
identical to the English one (likely left untranslated). Names that are the
same in every language are listed in SAME_IN_ALL_LANGUAGES.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LANGS = ["en", "ru", "kk"]
SAME_IN_ALL_LANGUAGES = set()  # add keys here only if a text must be identical in every language
ALLOWED_IDENTICAL = {"GitHub"}


def load(code):
    text = (ROOT / "src" / "js" / "i18n" / f"{code}.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("= {") + 2:text.rindex("}") + 1])


def main():
    dicts = {code: load(code) for code in LANGS}
    problems = []

    all_keys = set().union(*dicts.values())
    for code, d in dicts.items():
        for key in sorted(all_keys - set(d)):
            problems.append(f"{code}: missing key '{key}'")
        for key, value in d.items():
            if not str(value).strip():
                problems.append(f"{code}: empty value for '{key}'")

    html = (ROOT / "src" / "index.html").read_text(encoding="utf-8")
    used = set(re.findall(r'data-i18n="([^"]+)"', html))
    used |= {pair.split(":")[1] for attr in re.findall(r'data-i18n-attr="([^"]+)"', html) for pair in attr.split(";")}
    used |= {"meta.title", "meta.description", "menu.open", "menu.close"}
    for key in sorted(used - dicts["en"].keys()):
        problems.append(f"index.html uses '{key}', which is not in the dictionaries")
    for key in sorted(set(dicts["en"]) - used):
        problems.append(f"dictionary key '{key}' is never used in index.html")

    for code in ["ru", "kk"]:
        for key, value in dicts[code].items():
            if value == dicts["en"].get(key) and value not in ALLOWED_IDENTICAL and key not in SAME_IN_ALL_LANGUAGES:
                problems.append(f"{code}: '{key}' is identical to English ('{value}') — not translated?")

    counts = {code: len(d) for code, d in dicts.items()}
    if problems:
        print(f"FAIL — keys per language: {counts}")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"OK — {counts['en']} keys in each of {', '.join(LANGS)}; all keys used; nothing left in English")


if __name__ == "__main__":
    main()
