import json
import os
import re
import sys
from urllib.parse import urlparse

DOCUMENTATION_DOMAINS = [
	"github.com",
]


def is_valid_url(url: str) -> bool:
	parts = urlparse(url)
	return all((parts.scheme, parts.netloc, parts.path))


def is_documentation_link(word: str) -> bool:
	if not word.startswith("http") or not is_valid_url(word):
		return False

	parsed_url = urlparse(word)
	if parsed_url.netloc in DOCUMENTATION_DOMAINS:
		return parsed_url.path.lower().startswith("/slayknoxx/erp")

	return False


def contains_documentation_link(body: str) -> bool:
	return any(is_documentation_link(word) for line in body.splitlines() for word in line.split())


def check_pull_request(payload: dict) -> "tuple[int, str]":
	title = (payload.get("title") or "").lower().strip()
	head_sha = (payload.get("head") or {}).get("sha")
	body = payload.get("body") or ""

	# Skip if no documentation link and no docs label
	labels = [label["name"].lower() for label in payload.get("labels", [])]
	if "documentation" not in labels and not contains_documentation_link(body):
		return 0, "No documentation link found."

	return 0, "Documentation link found."


if __name__ == "__main__":
	payload = json.loads(sys.stdin.read())
	code, message = check_pull_request(payload)
	print(message)
	sys.exit(code)
