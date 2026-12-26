# Rain Predictor

Predicts whether it will rain tomorrow (at least 1 mm) near
Tulu Awuliya, South Wollo, Ethiopia.

## Data
NASA POWER daily weather, 2015-2025.

## Results
Random forest, trained on 2015-2022, tested on 2023-2025.

| Method | Accuracy |
|---|---|
| Random forest | 83.5% |
| Baseline (tomorrow = today) | 83.2% |

## Limitations
The data are grid estimates, not local station readings.
This is a learning project, not a tool for farming decisions.

## How to run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python load_data.py
python explore.py
python train.py
```