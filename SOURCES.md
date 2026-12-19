# Evidence and replication

The project distributes a curated table of numeric facts and source links. No complete issuer document is bundled.

- `facts/issuer.json` contains NVIDIA's quarterly revenue in USD millions, its next-quarter midpoint in the same units and the stated plus/minus range as a percentage of the midpoint. Each row links to the original NVIDIA publication. Use the quarterly revenue row, including for fiscal fourth quarters. The first entry supplies a comparison baseline.
- `facts/reports.json` contains annual report dates and links. The operational topics and PDF page numbers are in `facts/cn.json`. Each scope is an analyst label for an industry topic.
- `facts/cn.json` also records public Q3 reports, page numbers and company-wide changes in revenue, net income attributable to shareholders and net cash flow from operations. Values are cumulative January to September 2026 percentages versus the same period in 2025. A negative percent can mean a decline in a positive amount. These are not single-quarter growth rates.
- SHA-256 values record the original file bytes during extraction. Live publisher HTML can change even when the financial figures stay the same.
- To refresh the local snapshot, verify the next consecutive official quarter, extend the JSON facts and rebuild. Unknown or missing company evidence should stay unavailable. Maintain each date cutoff when adding later reports. The trial includes one annual report and one nine-month report per company.

The research hypothesis was inspired by [Sequoia's June 2024 analysis](https://sequoiacap.com/article/ais-600b-question). It is an independent research project with no affiliation to the cited firms.
