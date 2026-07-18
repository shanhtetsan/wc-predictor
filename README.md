# World Cup 2026 Predictor

An ML model that predicts the 2026 World Cup winner, trained on 150+ years of
international football results, with a Streamlit dashboard on top.

## How it's structured

```
wc-predictor/
├── data/
│   └── results.csv              # raw dataset (1872-2026)
├── worldcup_predictor_v2.ipynb  # research notebook: train + export
├── artifacts/
│   └── model.pkl                # trained model + Elo ratings + simulation results
└── app/
    ├── app.py                   # page layout only
    ├── data.py                  # loads artifacts/model.pkl, exposes clean functions
    ├── style.py                 # design tokens + CSS
    ├── components.py            # reusable HTML pieces (market card, odds row, etc.)
    └── requirements.txt
```

**Why it's split this way:** the notebook is where you experiment and it's
allowed to be slow (retrains the model, reruns 5,000 simulations). The app is
what gets shipped, and it should never retrain anything -- it just loads
`artifacts/model.pkl` and renders it. That's why `app.py` doesn't import
`sklearn` at all.

If you want to change:
- **the model or features** -> edit the notebook, re-run it, `artifacts/model.pkl` updates
- **the look** -> edit `style.py` (colors/fonts) or `components.py` (markup)
- **what's on the page / tab order** -> edit `app.py` only

## Running it locally

```bash
cd app
pip install -r requirements.txt
streamlit run app.py
```

Opens at `http://localhost:8501`.

## Updating the model

Whenever you want to retrain (e.g. after adding a feature, or once the 2026
final result is known):

1. Open `worldcup_predictor_v2.ipynb`
2. Run all cells -- the last section overwrites `artifacts/model.pkl`
3. Restart the Streamlit app (or it'll pick up the new file on next reload,
   since `load_artifacts()` is cached per server process)

## Deploying it publicly (later)

Push this repo to GitHub, then connect it at
[share.streamlit.io](https://share.streamlit.io) (Streamlit Community Cloud,
free). Point it at `app/app.py` as the entry file.
