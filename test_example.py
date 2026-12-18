"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert out["check"]["tool"] == "check_merch_order"
    assert out["budget"]["required"] == ["items", "zip"]
    assert "create_order" not in str(out)
    t = next(t for t in data[0]["result"]["tools"] if t["name"] == "check_merch_order")
    t["annotations"]["readOnlyHint"] = False
    assert summarize(data)["check"] == "review"
    t["annotations"]["readOnlyHint"] = True
    t["inputSchema"]["required"].append("unexpected")
    assert summarize(data)["check"] == "review"
    data[0]["result"]["tools"] = []
    assert set(summarize(data).values()) == {"review"}


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
