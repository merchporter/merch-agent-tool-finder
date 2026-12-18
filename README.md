# Find the right MerchPorter MCP tool for a buying task

A buyer drops a printer quote into chat. The assistant needs to review the numbers. A call to create a new quote would leave a new record and answer a different question.

[MerchPorter](https://merchporter.com/) exposes a planning server for merch buyers. This example reads its advertised tools and checks the input fields for four specific tasks. A tool outside the short list stays out of the result, even if the server marks it read-only.

## Try this with an agent

> Which tools on this connection can check my existing printer quote, compare two bids, find local printers and estimate a US order? List the required inputs. Stop before running any of them.

## How it works

Connect a compatible client using the [MerchPorter setup guide](https://merchporter.com/docs#install-kit). Choose the planning server. After initialization, inspect `tools/list` and use the schemas from this connection. The included Python utility makes a single discovery request to the [planning endpoint](https://merchporter.com/docs#mcp).

| Buyer intent | Candidate tool | What to confirm |
|---|---|---|
| Check a printer's offer | `check_merch_order` | One product and currency |
| Compare revisions | `compare_print_quotes` | Unchanged requirements |
| Find local shops | `find_print_shops` | Shop location and product |
| Test a US budget | `optimize_order` | ZIP as text and a product line |

The allowlist is deliberate. A stock lookup needs a SKU and a size collection creates a form. Neither is required to read a printer quote. A tool annotation helps select candidates, but the buyer still decides what to share.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

In the recorded sample all four tools pass. Remove a tool, change its required fields or remove the read-only hint and the affected task goes to review. The module never calls a discovered tool.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/mcp
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {}
}
```

Open the [public API description](https://merchporter.com/openapi.json) for the equivalent REST requests. When wiring this into a real client, keep order submission and private approval links outside discovery.

---

Published by MerchPorter · Agent examples · 01 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
