"""Phase 0: build an EVIDENCE-BASED source coverage matrix from SEC EDGAR.

For each candidate company:
  * submissions API  -> filer type, fiscal year end, SIC, counts of key forms
  * companyfacts API -> for each standard metric: which XBRL tags exist, units,
                        how many annual / quarterly periods, earliest/latest period

Writes:
  reports/source_coverage_matrix.csv   (long format: company x metric)
  reports/filer_profile.csv            (company-level filing facts)

Raw payloads are cached under data/raw/sec/ with provenance sidecars, so re-running is
free and offline. Use --refresh to re-download.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from aico.coverage import find_metric_tags, summarize_metric  # noqa: E402
from aico.settings import load_settings  # noqa: E402
from aico.sources.sec_client import (  # noqa: E402
    SecClient,
    SecFetchError,
    companyfacts_url,
    submissions_url,
)

KEY_FORMS = ["10-K", "10-Q", "20-F", "6-K", "8-K", "S-1", "424B4"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="ignore cache and re-download")
    args = parser.parse_args()

    settings = load_settings()
    client = SecClient(
        settings.sec_user_agent, settings.data_dir / "raw" / "sec", settings.sec_max_rps
    )
    companies = yaml.safe_load((ROOT / "config/companies.yaml").read_text())["companies"]
    metrics = yaml.safe_load((ROOT / "config/metric_tags.yaml").read_text())["metrics"]

    filer_rows, coverage_rows = [], []
    for co in companies:
        cik = co["cik"]
        sub = client.get_json(submissions_url(cik), f"submissions/{cik}", args.refresh)
        recent = sub.data["filings"]["recent"]
        # "recent" holds the latest ~1000 filings; enough for form-type presence checks.
        form_counts = Counter(recent["form"])
        filer_rows.append(
            {
                "company": co["id"],
                "name": sub.data.get("name"),
                "fiscal_year_end_mmdd": sub.data.get("fiscalYearEnd"),
                "sic": sub.data.get("sic"),
                "sic_description": sub.data.get("sicDescription"),
                "earliest_recent_filing": min(recent["filingDate"])
                if recent["filingDate"]
                else None,
                **{f"n_{f}": form_counts.get(f, 0) for f in KEY_FORMS},
                "submissions_retrieved_at": sub.retrieved_at,
            }
        )

        try:
            cf = client.get_json(companyfacts_url(cik), f"companyfacts/{cik}", args.refresh)
            facts = cf.data.get("facts", {})
        except SecFetchError as exc:
            print(f"[warn] {co['id']}: no companyfacts ({exc.status})")
            facts = {}

        for metric, spec in metrics.items():
            taxonomy, tag_payloads = find_metric_tags(facts, spec)
            summary = summarize_metric(tag_payloads, spec["period_type"])
            coverage_rows.append(
                {"company": co["id"], "metric": metric, "taxonomy": taxonomy, **summary}
            )
        print(f"[ok] {co['id']:5s} facts taxonomies={list(facts)}")

    out = ROOT / "reports"
    out.mkdir(exist_ok=True)
    pd.DataFrame(filer_rows).to_csv(out / "filer_profile.csv", index=False)
    cov = pd.DataFrame(coverage_rows)
    cov.to_csv(out / "source_coverage_matrix.csv", index=False)

    pivot = cov.pivot(index="company", columns="metric", values="status")
    print("\nStatus matrix (good = >=5 FY and >=16 quarters available):\n")
    print(pivot.to_markdown())


if __name__ == "__main__":
    main()
