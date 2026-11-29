# Strukturranking – Vergleich (Seeds 1, 2, 3)

Manifest `4ef403676f16…`, Code `0df29ee63`, NumPy 2.5.4, scikit-learn 1.9.1.

| Rolle | Gruppen | Basistabellen | Beispiele | Positive |
|---|---|---:|---:|---:|
| train | 26october, january_tune, test-CurrentTune | 9 | 558 | 72 |
| validation | mazda | 4 | 256 | 32 |
| test | honda, hyundai | 7 | 448 | 56 |

Leckage: {"purged_tables": {"within_role": 7, "train_vs_validation": 0, "vs_test": 2}, "identical_feature_rows": {"train-validation": 0, "test-train": 0, "test-validation": 0}, "augmentation": "after split, separate seed per role"}

| Kandidat | F1 Test (Mittel über Seeds) | Präzision | Trefferquote | PR-AUC | F1 leichte Neg. | F1 schwere Neg. | F1 95 % (Seed 1) | Overfit-Lücke | ms/Beispiel |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| no_ai_surface_evidence | 0.326 | 0.211 | 0.714 | 0.525 | 0.468 | 0.469 | [0.254, 0.3862] | – | 0.386 |
| shipped_ranker_v113 | 0.649 | 0.523 | 0.857 | 0.658 | 0.832 | 0.703 | [0.5275, 0.8116] | – | 0.671 |
| shipped_synthetic_v110 | 0.197 | 0.402 | 0.131 | 0.276 | 0.199 | 0.229 | [0.0, 0.4528] | – | 0.717 |
| logreg | 0.479 | 0.597 | 0.53 | 0.589 | 0.551 | 0.548 | [0.0923, 0.5641] | -0.1114 | 0.001 |
| extratrees_32x6 | 0.568 | 0.542 | 0.613 | 0.574 | 0.645 | 0.651 | [0.3689, 0.8991] | 0.0279 | 0.007 |
| gbm | 0.55 | 0.521 | 0.601 | 0.611 | 0.623 | 0.64 | [0.4898, 0.7761] | 0.1404 | 0.023 |
| mlp_16 | 0.482 | 0.688 | 0.452 | 0.624 | 0.541 | 0.52 | [0.0896, 0.6353] | 0.1858 | 0.001 |
| hybrid_gbm | 0.531 | 0.615 | 0.476 | 0.628 | 0.584 | 0.573 | [0.381, 0.88] | 0.1135 | 0.033 |
| similarity_knn5 | 0.349 | 0.338 | 0.369 | 0.235 | 0.399 | 0.444 | [0.0638, 0.4286] | 0.6352 | 0.018 |
