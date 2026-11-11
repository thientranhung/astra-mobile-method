"""aggregate() on the cases real Apple reports taught us (docs/plans/app-store-connect.md, Phase 1c)."""

from pm_assistant.tools.app_store_sales import aggregate

H = ["SKU", "Title", "Units", "Developer Proceeds", "Customer Price", "Currency of Proceeds",
     "Apple Identifier", "Parent Identifier", "Product Type Identifier"]
ROWS = [
    ["APP", "Printer", "5", "0", "0", " ", "111", "", "1F"],               # free downloads, blank currency
    ["iap1", "Weekly", "2", "0.70", "0.99", "USD", "999", "APP", "IAY"],   # two sales
    ["iap1", "Weekly", "-1", "0.70", "-0.99", "USD", "999", "APP", "IAY"],  # a refund
    ["iap1", "Weekly", "0", "0.35", "-0.50", "USD", "999", "APP", "IAY"],   # a partial refund
    ["other", "Other", "9", "1", "1", "USD", "222", "", "1F"],              # another app
]


def by_type(result):
    return {r["Product Type Identifier"]: r for r in result["rows"]}


def test_app_id_keeps_in_app_purchases_via_parent_sku():
    r = aggregate(ROWS, H, "111", ["Product Type Identifier"], 10)
    assert set(by_type(r)) == {"1F", "IAY"}
    assert r["rows_in_report"] == 4


def test_prices_are_per_unit_and_refunds_subtract():
    iay = by_type(aggregate(ROWS, H, "111", ["Product Type Identifier"], 10))["IAY"]
    assert iay["Customer Price × Units"] == round(2 * 0.99 - 0.99 - 0.50, 2)
    assert iay["Developer Proceeds × Units"] == round(2 * 0.70 - 0.70 - 0.35, 2)
    assert "Developer Proceeds" not in iay


def test_money_is_grouped_by_currency_and_blank_currency_named():
    r = aggregate(ROWS, H, "111", ["Product Type Identifier"], 10)
    assert r["currency_added_to_grouping"] == ["Currency of Proceeds"]
    assert by_type(r)["1F"]["Currency of Proceeds"] == "(none)"


def test_malformed_rows_are_counted_not_silently_dropped():
    r = aggregate(ROWS + [["short"]], H, "", [], 10)
    assert any("wrong number of columns" in w for w in r["warnings"])


def test_subscription_counts_kept_prices_dropped():
    h = ["App Name", "App Apple ID", "Customer Price", "Developer Proceeds", "Proceeds Currency",
         "Active Standard Price Subscriptions", "Grace Period", "Free Trial Offer Code Subscriptions"]
    r = aggregate([["P", "1", "7.99", "5.59", "USD", "100", "3", "2"]], h, "1", ["App Name"], 5)
    assert r["measures"] == ["Active Standard Price Subscriptions", "Grace Period", "Free Trial Offer Code Subscriptions"]
    assert r["currency_added_to_grouping"] is None
    assert any("snapshot" in w for w in r["warnings"])


def test_ungrouped_events_warn():
    h = ["Event Date", "Event", "App Apple ID", "Quantity", "Consecutive Paid Periods"]
    r = aggregate([["2026-09-20", "Renew", "1", "5", "3"], ["2026-09-20", "Cancel", "1", "2", "1"]], h, "", [], 5)
    assert r["measures"] == ["Quantity"]
    assert any("Group by Event" in w for w in r["warnings"])
    assert not aggregate([["2026-09-20", "Renew", "1", "5", "3"]], h, "", ["Event"], 5)["warnings"]
