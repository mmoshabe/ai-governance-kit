# Detector evaluation

415 generated messages (190 containing sensitive data, 225 hard negatives). Median scan time well under a millisecond: 0.082 ms per message on average.

| Data class | Found (true positives) | False alarms | Missed | Precision | Recall |
|---|---|---|---|---|---|
| card_number | 25 | 1 | 0 | 96% | 100% |
| email | 25 | 0 | 0 | 100% | 100% |
| health | 25 | 0 | 0 | 100% | 100% |
| iban | 25 | 0 | 0 | 100% | 100% |
| national_id | 25 | 0 | 0 | 100% | 100% |
| phone | 25 | 0 | 0 | 100% | 100% |
| sa_id_number | 25 | 0 | 0 | 100% | 100% |
| secret | 15 | 0 | 0 | 100% | 100% |

## Messages scored wrong (1)

- `Reference 218200287829000 for the bank transfer.`: expected {'health': 0}, found {'card_number': 1, 'health': 0}

Limits: names and street addresses are not detected at all (no named-entity model); see detect.py.
