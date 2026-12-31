# brioq Job Watch · Remote jobs with salary ranges

[Preview the 5-job Greenhouse search](https://apify.com/brioq/remote-jobs-ats-aggregator/examples/greenhouse-remote-job-salaries) at Dropbox, GitLab and Coinbase. Up to $0.01 in result fees at list price. Check your limit before running.

[Preview the 25-job search on Apify](https://apify.com/brioq/remote-jobs-ats-aggregator/examples/remote-jobs-with-published-pay) for Ramp, Cohere, n8n. Up to $0.05 in result fees at list price. Opening the example starts no run. Review your spending limit first.

[Preview five sample jobs](https://paklik1102.github.io/brioq_tools/#sample) or [download the CSV](https://paklik1102.github.io/brioq_tools/greenhouse-job-sample.csv). Selected from a Greenhouse test on 2026-12-31 UTC. Current postings can change or expire.

## SQL and automation examples

[Run a query in your browser](https://paklik1102.github.io/brioq_tools/remote-jobs-sql-python.html) or download [standalone SQLite](https://paklik1102.github.io/brioq_tools/remote-pay-coverage.sql). Test the [five-job JSON](https://paklik1102.github.io/brioq_tools/greenhouse-job-sample.json) with the [Python script](https://paklik1102.github.io/brioq_tools/salary_bands.py) or [Postman collection](https://paklik1102.github.io/brioq_tools/job-watch.postman_collection.json). These samples make no Apify requests. Count job IDs separately from pay ranges.

## Check the employer list first

[Filter employers in Google Sheets](https://paklik1102.github.io/brioq_tools/remote-jobs-google-sheets.html) with one formula. Preview the dated counts or download a CSV for free.

[Check Greenhouse pay for up to five jobs](https://paklik1102.github.io/brioq_tools/remote-jobs-by-company.html#greenhouse) at Dropbox, GitLab and Coinbase. The counts below cover board listings only. A posting can include extra salary ranges on its detail page. [Reproduce a two-range example in Python](https://dev.to/brio_vaughn/why-a-missing-salary-field-can-hide-two-pay-ranges-in-the-greenhouse-job-board-api-d4m).

Use the 2026-12-31 UTC snapshot in [the company directory](https://paklik1102.github.io/brioq_tools/remote-jobs-by-company.html). A blank means unverified. Zero means no matching job in the feed. Use the CSV in a spreadsheet or change the notebook filters and run all cells. The notebook prepares a search without sending it to Apify.

Download [company counts (CSV)](https://paklik1102.github.io/brioq_tools/remote-job-coverage.csv) and [the Python notebook](https://paklik1102.github.io/brioq_tools/remote-job-coverage.ipynb) or [open it in Google Colab](https://colab.research.google.com/github/paklik1102/brioq_tools/blob/main/remote-job-coverage.ipynb).

Find new and revised openings in two job exports. [Open the free tools](https://paklik1102.github.io/brioq_tools/) in your browser or [download the ZIP](https://github.com/paklik1102/brioq_tools/archive/refs/heads/main.zip), extract the folder and open `index.html`. No installation or API key required.

## Get your first job export

Pick a search on the homepage to review the companies, date range and result fees. Opening a search does not start a run. Save the full JSON after your first run. Use the same filters and version later to compare two snapshots.

## Try the job tracker

1. Switch between New, Revised and Same on the sample board.
2. Choose **Compare my own exports** to load an earlier and a later CSV or JSON file. Use the same filters and the same Actor version. Choose **Saved jobs and revisions** or all fields. Overview omits id and revision.
3. Select a filter and download the review CSV. Missing jobs may still be open.
4. Open Job watch to prepare your next search or export regional pay bands.

Domain review also includes a sample. Compare registry expiry dates and check age in days.

## n8n salary workflow

Open [the interactive demo](https://paklik1102.github.io/brioq_tools/n8n-job-salary-bands.html) to compare two brioq exports locally. Import [the salary review workflow](https://paklik1102.github.io/brioq_tools/n8n-salary-review.json) into n8n for a ZIP with current pay, job coverage and pay changes. The example shows a $5,000 increase in both US bounds and no change in Canada. Replace the whole **Job input** object with the downloaded input. Use the same filters, sources and version for both full snapshots. A missing job may still be open.

For the older single CSV workflow, import [the workflow JSON](https://paklik1102.github.io/brioq_tools/n8n-job-pay-bands.json) into n8n. If Code nodes are disabled, use the [built-in nodes version](https://github.com/paklik1102/brioq_tools/releases/download/v1.2.0/n8n-job-pay-bands-native.json) instead. Run manually to export three rows from two fictional jobs. Download **salary-bands.csv** from the last node. No API calls or credentials. For real results, replace the jobs array in **Job input** with a full brioq JSON export. Review your n8n storage settings before importing any data.

## Editable Apify examples

- [AI company jobs from the last 7 days](https://apify.com/brioq/remote-jobs-ats-aggregator/examples/ai-company-jobs-past-week) — Explore openings at OpenAI, Anthropic and Perplexity. See [the guide](https://paklik1102.github.io/brioq_tools/ai-company-jobs-past-week.html) for the input and estimated fees.
- [Remote jobs with salaries](https://apify.com/brioq/remote-jobs-ats-aggregator/examples/remote-jobs-with-published-pay) — Compare regional pay bands without double-counting roles. See [the guide](https://paklik1102.github.io/brioq_tools/remote-jobs-with-published-pay.html) for the input and estimated fees.
- [Sales roles across employers](https://apify.com/brioq/remote-jobs-ats-aggregator/examples/sales-openings-across-company-careers-pages) — Filter by job title and skip internships. See [the guide](https://paklik1102.github.io/brioq_tools/sales-openings-across-company-careers-pages.html) for the input and estimated fees.
- [Domain expiry checklist](https://apify.com/brioq/rdap-domain-availability-checker/examples/check-domain-portfolio-expiry-dates) — Sort registry expiry dates and find gaps in your records. See [the guide](https://paklik1102.github.io/brioq_tools/check-domain-portfolio-expiry-dates.html) for the input and estimated fees.
- [Bulk registration dates](https://apify.com/brioq/rdap-domain-availability-checker/examples/bulk-domain-registration-dates) — Compare the creation dates published by registries. See [the guide](https://paklik1102.github.io/brioq_tools/bulk-domain-registration-dates.html) for the input and estimated fees.

## Privacy and cost

The files run in your browser. Keep your private inputs, exports and histories off GitHub. Opening a link does not start an Actor. Collecting fresh data on Apify may incur fees. Check your plan and limit before running. Published by brioq.
