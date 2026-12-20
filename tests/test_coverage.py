from aico.coverage import classify_duration, find_metric_tags, summarize_metric


def row(start, end, form="10-Q", val=1.0):
    return {"start": start, "end": end, "val": val, "form": form, "accn": "x", "filed": end}


def test_classify_duration_buckets():
    assert classify_duration("2024-07-01", "2024-09-30") == "Q"
    assert classify_duration("2024-01-01", "2024-06-30") == "H1"
    assert classify_duration("2024-01-01", "2024-09-30") == "9M"
    assert classify_duration("2024-01-01", "2024-12-31") == "FY"
    assert classify_duration(None, "2024-12-31") == "instant"
    # 53-week fiscal year (e.g. NVIDIA) still counts as FY
    assert classify_duration("2023-01-30", "2024-01-28") == "FY"


def test_comparative_values_are_deduplicated():
    # Same quarter appears in the original 10-Q and as a comparative in next year's 10-Q.
    payload = {"units": {"USD": [row("2024-07-01", "2024-09-30"), row("2024-07-01", "2024-09-30")]}}
    s = summarize_metric({"Revenues": payload}, "duration")
    assert s["q_direct"] == 1


def test_ttm_column_in_10q_is_not_a_fiscal_year():
    # Amazon-style: 10-Q reports a trailing-twelve-month cash-flow column.
    payload = {
        "units": {
            "USD": [
                row("2023-10-01", "2024-09-30", form="10-Q"),  # TTM, not FY
                row("2023-01-01", "2023-12-31", form="10-K"),  # real FY
            ]
        }
    }
    s = summarize_metric({"PaymentsToAcquireProductiveAssets": payload}, "duration")
    assert s["fy_count"] == 1


def test_non_periodic_forms_are_ignored():
    payload = {"units": {"USD": [row("2024-01-01", "2024-12-31", form="S-1")]}}
    assert summarize_metric({"Revenues": payload}, "duration")["status"] == "none"


def test_find_metric_tags_prefers_us_gaap_then_ifrs():
    facts = {"ifrs-full": {"Revenue": {"units": {}}}}
    spec = {"us-gaap": ["Revenues"], "ifrs-full": ["Revenue"]}
    taxonomy, found = find_metric_tags(facts, spec)
    assert taxonomy == "ifrs-full" and list(found) == ["Revenue"]
