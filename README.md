# Swiss Glacier Mapping

Mapping Swiss glaciers from Sentinel-2 with deep learning: trained on the
2016 Swiss Glacier Inventory, tested on the 2023 inventory.

> Status: work in progress.

## Goal
<!-- One paragraph: problem, approach, main result (fill in later). -->

## Results
<!-- Table and maps once available. -->

## Setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"        # add ,ml for training: ".[dev,ml]"
pre-commit install
pytest
```

## Repository structure
- `configs/`: settings for regions, years, bands, model
- `src/glacier/`: the package (data, baseline, models)
- `scripts/`: entry points
- `tests/`: unit tests
- `docs/decisions.md`: key design choices

## Data and licences
- Swiss Glacier Inventories 2016 and 2023: GLAMOS, CC BY 4.0
- Sentinel-2: contains modified Copernicus Sentinel data
- Data are not stored in this repository.

## Use of AI tools
<!-- e.g. AI used for boilerplate and tests; core pipeline written and verified by the author. -->

## License
MIT
