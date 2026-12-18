"""Find the right MerchPorter MCP tool for a buying task."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/mcp",
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/list",
            "params": {}
        }
    ]
]


TASKS = {
    "check_merch_order": ("check", {"item", "quantity"}),
    "compare_print_quotes": ("compare", {"requirements", "first", "second"}),
    "find_print_shops": ("find", set()),
    "optimize_order": ("budget", {"zip", "items"}),
}


def summarize(responses):
    reply, = responses
    if "error" in reply:
        raise ValueError("MCP discovery failed")
    tools = reply["result"]["tools"]
    report = {}
    for name, (intent, required) in TASKS.items():
        matches = [t for t in tools if t.get("name") == name]
        if len(matches) != 1:
            report[intent] = "review"
            continue
        tool = matches[0]
        schema = tool["inputSchema"]
        fields = set(schema.get("properties", {}))
        actual = set(schema.get("required", []))
        safe = tool.get("annotations", {}).get("readOnlyHint") is True
        if safe and required == actual and required <= fields:
            report[intent] = {"tool": name, "required": sorted(actual)}
        else:
            report[intent] = "review"
    return report


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
