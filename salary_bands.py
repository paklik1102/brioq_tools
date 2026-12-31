"""Turn one brioq job export into pay-band rows. Python 3, standard library.

python salary_bands.py                        # read the public sample
python salary_bands.py jobs.json > bands.json # process a local JSON array offline

Use a full JSON export from one run. Keep IDs to count unique openings.
https://paklik1102.github.io/brioq_tools/remote-jobs-sql-python.html
"""
import json
import math
from pathlib import Path
import sys
from urllib.request import urlopen

SAMPLE = "https://paklik1102.github.io/brioq_tools/greenhouse-job-sample.json"


def rows(jobs):
    if not isinstance(jobs, list):
        raise ValueError("Use one JSON array of jobs.")
    seen = set()
    for job in jobs:
        if not isinstance(job, dict):
            raise ValueError("Expected a job object.")
        key = job.get("id")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("Missing or duplicate job ID.")
        seen.add(key)
        bands = job.get("salaryRanges")
        if not isinstance(bands, list):
            raise ValueError("Use the complete JSON export with salaryRanges.")
        for band in bands or [{}]:
            if not isinstance(band, dict):
                raise ValueError("Expected a salary range object.")
            low, high = band.get("min"), band.get("max")
            for amount in (low, high):
                if amount is not None and (type(amount) not in (int, float) or not math.isfinite(amount) or amount <= 0):
                    raise ValueError("Expected a positive, finite salary amount.")
            if bands and low is None and high is None:
                raise ValueError("A salary range needs at least one bound.")
            if low is not None and high is not None and low > high:
                raise ValueError("Reversed salary range.")
            yield dict(jobId=key, company=job["company"], title=job["title"], url=job["url"],
                       label=band.get("label"), minimum=low, maximum=high,
                       currency=band.get("currency"), period=band.get("period"))


def main():
    if len(sys.argv) == 1:
        with urlopen(SAMPLE, timeout=25) as response:
            jobs = json.load(response)
    elif len(sys.argv) == 2:
        jobs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    else:
        raise SystemExit("Usage: python salary_bands.py [jobs.json]")
    print(json.dumps(list(rows(jobs)), allow_nan=False, indent=2))


if __name__ == "__main__":
    main()
