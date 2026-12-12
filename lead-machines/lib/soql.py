"""Tiny Socrata SoQL client shared by the machines."""
import json, sys, urllib.parse, urllib.request


def soql(resource_url, query, timeout=240):
    url = resource_url + "?" + urllib.parse.urlencode({"$query": query})
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.load(r)


if __name__ == "__main__":          # python3 soql.py <resource.json url> "<SoQL>"
    for row in soql(sys.argv[1], sys.argv[2]):
        print(" | ".join(f"{v}" for v in row.values()))
