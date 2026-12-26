# cbam-eudr-cross-compliance-repro

Reproduction material for the manuscript "One supplier, two regimes: Shared data infrastructure, sequencing and policy options for Chinese exporters under the EU CBAM and the EU Deforestation Regulation" by Qi Chen (submitted to *Ecological Economics*, Analysis).

**No personal or customer data are included. Case material discussed in the paper is synthetic/illustrative.**

## Contents

- `data/field_mapping.csv` - 114 supplier data fields (37 CBAM, 77 EUDR) with the data object (D1-D9) assigned by the author. Columns: regime, section_or_id, field, data_object. Chinese field labels from the internal kit were rendered in English.
- `data/object_counts.csv` - counts and shares of fields per data object and regime.
- `data/scope_overlap.txt` - recorded output of the tariff-scope comparison between CBAM Annex I and EUDR Annex I (as amended by Delegated Regulation (EU) 2026/2102).
- `recount_objects.py` - recomputes `object_counts.csv` and the backbone shares (D1-D5) from `field_mapping.csv`.

## Run

```
python3 recount_objects.py
```

Python 3.8+, standard library only.

## Not included

The source specifications and source code of the author's commercial CBAM and EUDR engines are proprietary and are not included. The scope-overlap script reads the engines' internal product tables, so only its recorded output is deposited. Legal texts are available from EUR-Lex and the website of China's Ministry of Ecology and Environment.

## Licence

Scripts are licensed under the MIT License. Data, tables and this README are licensed under CC BY 4.0. See `LICENSE`.
