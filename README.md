# Process Automation Opportunity Assessment and Benefits Modelling

> Synthetic learning project built Dec 2026 for internship preparation. All data is synthetic and generated for demonstration; no employer or customer data is used.

Assesses manual processes for automation using volume, handling time, error rate and complexity, estimating annual hours saved with transparent assumptions.

## Architecture

```mermaid
flowchart LR
    Process inventory --> Volume and time data --> Suitability scoring --> Benefits model --> Recommendation --> Roadmap
```

## What it demonstrates

- Clear input validation and documented scoring or routing rules
- Human review gates where automated decisions carry risk
- Auditable outputs with owners, reasons and measurable outcomes
- Standard library only Python, so the demo runs anywhere

## Run

```bash
python3 main.py
python3 -m unittest -q
```

## Limitations

Synthetic demo data only. Thresholds in `config.json` are illustrative and would be calibrated with stakeholders, real volumes and governance owners before any production use.
