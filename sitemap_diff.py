"""Compara dos sitemaps XML locales sin acceder a la red."""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

NAMESPACE = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def read_sitemap(path):
    root = ET.parse(path).getroot()
    ns = NAMESPACE if root.tag.startswith(NAMESPACE) else ""
    if root.tag == ns + "sitemapindex":
        raise ValueError(f"{path}: es un índice. Compara sus sitemaps hijos.")
    if root.tag != ns + "urlset":
        raise ValueError(f"{path}: se esperaba una raíz urlset.")
    urls = set()
    for entry in root.findall(ns + "url"):
        locations = entry.findall(ns + "loc")
        if len(locations) != 1:
            raise ValueError(f"{path}: cada entrada url debe contener un loc.")
        url = (locations[0].text or "").strip()
        parsed = urlsplit(url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError(f"{path}: loc requiere una URL HTTP(S) absoluta.")
        urls.add(url)
    return urls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("anterior", type=Path)
    parser.add_argument("actual", type=Path)
    parser.add_argument("--fail-on-removed", action="store_true",
                        help="Devuelve código 1 si desaparecieron URLs.")
    args = parser.parse_args()
    try:
        before = read_sitemap(args.anterior)
        after = read_sitemap(args.actual)
    except (OSError, ValueError, ET.ParseError, LookupError) as error:
        parser.exit(2, f"Error: {error}\n")
    removed = sorted(before - after)
    report = {"anterior": len(before), "actual": len(after),
              "conservadas": len(before & after), "retiradas": removed,
              "agregadas": sorted(after - before)}
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return int(args.fail_on_removed and bool(removed))


if __name__ == "__main__":
    sys.exit(main())
