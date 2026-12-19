# Orbit Alpha · 星轨

**Check an AI infrastructure claim against the filings.** Compare NVIDIA quarterly revenue with its earlier guidance, then inspect what four Chinese power and cooling companies had disclosed by that date.

[中文试用版下载](https://github.com/yepinggu66/orbit-alpha/releases/latest/download/orbit-alpha-zh.html) · [Download English trial](https://github.com/yepinggu66/orbit-alpha/releases/latest/download/orbit-alpha-en.html) · [All downloads](https://github.com/yepinggu66/orbit-alpha/releases/latest)

Save the HTML file and open it in a browser. The dashboard runs locally without an account, API key or subscription. Only external reference links and the optional email link leave the page. On a phone, use a browser that permits local HTML or open the file on a computer.

![Orbit Alpha research example](demo/preview.png)

## What a researcher can check

- Review 24 consecutive comparisons from FY2021 Q4 through FY2027 Q3. A gap is actual revenue divided by the previous quarter’s management guidance midpoint, minus one. All source amounts are USD millions. No analyst consensus is used.
- Inspect annual report evidence and Jan–Sep 2026 results for Envicool, Sieyuan Electric, Eaglerise and TBEA. The dashboard hides filings dated on or after the selected release.
- Export a JSON evidence record or copy a note with primary source links. The underlying public facts are included in the downloaded snapshot. Filtering by date is a display and research control.
- Ask a local MCP client to check a specific fiscal quarter and company. The tools calculate and retrieve evidence. They make no trades or network calls.

**Example.** NVIDIA's [previous outlook](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2027/default.aspx) gave a midpoint of $108 billion. [FY2027 Q3 revenue](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) was $115.844 billion, a 7.26% gap. [Envicool’s earlier filing, p. 2](https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-10-27/bbdbb80c-c05d-44e7-9652-74e70b258a6c.PDF#page=2) showed nine-month revenue up 22.94% while net income attributable to shareholders declined 7.62%. Those figures do not establish an NVIDIA order or an effect from the later US announcement.

## Run locally

Python 3.12 was used for the reference build. The dashboard build and command-line queries use the standard library.

```sh
python orbit.py --build
python orbit.py "FY2027 Q3" 002837
python -m unittest test_orbit
```

For the optional agent tools, install the dependency from requirements.txt in an isolated environment and run `python test_agent.py` for a local protocol test. Set your MCP client's stdio command to the absolute Python executable in that environment with the absolute path to `agent.py` as its only argument.

| Tool | Input | Result |
|---|---|---|
| guidance_history | none | 24 quarterly gaps and source pairs |
| inspect_company | ticker, as_of in YYYY-MM-DD | Company disclosures available before the given date |
| check_readthrough | period such as FY2027 Q3, ticker such as 002837 | Evidence, sources and missing links |

## Scope

This is a historical snapshot. The issuer figures use original guidance. The August 2022 release had a [preliminary update](https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023) and is flagged. No point-in-time analyst consensus, live order flow, verified supplier relationships or return forecasts are included. The four companies form a fixed research sample. Company-level metrics may include unrelated operations. Historical releases may be corrected.

Data definitions and primary sources are in [SOURCES.md](SOURCES.md). Code is available under [MIT](LICENSE). Source publishers retain their rights to their own filings and materials.

## 中文说明

请从上方下载中文版 HTML，保存后用浏览器打开。切换英伟达财季、点击柱形或切换公司，即可对比历史营收与公司上季原始指引，并核对当时已披露的中国财报。公司级数据无法证明特定客户订单。研究示例仅供核查，无交易功能。

**Free trial and optional research pilot.** The local edition is free. For the planned membership waitlist or a one-off $49 pilot covering one company and one metric, email [yepinggu@outlook.com](mailto:yepinggu@outlook.com?subject=Orbit%20Alpha%20pilot) with the company, metric and decision you need to check. Scope is confirmed before work. Membership is not yet available for purchase. Please keep confidential information out of public issues.

定制简报或会员意向可发邮件至 yepinggu@outlook.com，写明一家公司和一个想核对的指标。没有自动订阅、自动扣款或后台追踪。
