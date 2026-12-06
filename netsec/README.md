# Verify or reproduce the project

**Just writing the paper? Go to the [outline](../paper/REPORT_OUTLINE.md).** These commands are for checking or rebuilding results. Run them from the repository root.

## Check the existing data

Python 3.9 or newer, standard library only. No network requests:

```sh
python3 -B -m unittest discover -s tests -v
PYTHONPATH=. python3 -B data/scaled_2026-12-05/verify_exports.py
```

## Rebuild the final exports offline

These commands read the preserved raw collection and overwrite generated exports. They do not rerun the crawler.

```sh
python3 -B -m netsec.analyze --run data/scaled_2026-12-05/raw --output data/scaled_2026-12-05/all_exports
python3 -B -m netsec.validate --sample data/scaled_2026-12-05/sample.csv --run data/scaled_2026-12-05/raw --archive data/scaled_2026-12-05/tranco-original.zip --provenance data/scaled_2026-12-05/sample.provenance.json --output data/scaled_2026-12-05/all_exports --allow-partial
python3 -B -m netsec.cohort --run data/scaled_2026-12-05/raw --output data/scaled_2026-12-05/exports_min12 --selection-output data/scaled_2026-12-05/selection.csv --min-pages 12 --min-sites 200 --max-sites 200 --selection-seed 20261205 --allow-partial
PYTHONPATH=. python3 -B data/scaled_2026-12-05/verify_exports.py
```

`--allow-partial` acknowledges the explicitly stopped run. It does not label all 1,000 candidate collections complete. The 200-site cap is selected from qualifying domains using seed 20261205.

## Rebuild graphs, tables, and ZIPs

Install plotting dependencies once in an environment of your choice, then:

```sh
python3 -m pip install matplotlib pillow
python3 paper/build_assets.py
python3 scripts/package_deliverables.py
```

The asset builder independently recomputes headline counts and every page-budget flag from page records. The packager checks ZIP integrity, exact selected-site membership, and member hashes. See [FILE_GUIDE.md](../FILE_GUIDE.md#code--only-if-reproducing-or-checking-the-implementation) for each code file's role.

For the measurement method, read [Approach](../paper/REPORT_OUTLINE.md#5-approach) and the actual [run metadata](../data/scaled_2026-12-05/raw/metadata.json). The collection-time code remains under `raw/source/`; later analysis changes do not replace that snapshot.
