# Spam Message Detector 🚫📩

A machine learning project that classifies SMS text messages as **spam** or **ham** (not spam), built with `scikit-learn`. It uses TF-IDF for text vectorization and a Logistic Regression classifier, achieving **~98% accuracy** on the test set.

## 📁 Project Structure

```
spam_message_detector/
├── app.py                    # Streamlit demo
├── model.joblib              # Trained classifier
├── vectorizer.joblib         # Fitted TF-IDF vectorizer
├── pyproject.toml            # Project dependencies
├── uv.lock                   # Locked dependency versions
├── tests/                    # Streamlit smoke test
├── data/
│   └── spam.csv              # SMS Spam Collection dataset
├── notebook/
│   └── spam_detector.ipynb   # Data cleaning, training, evaluation, and a CLI demo
└── README.MD
```

## 📊 Dataset

The model is trained on the [SMS Spam Collection Dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), a set of 5,572 SMS messages labeled as either `ham` (legitimate) or `spam`.

| Label | Count |
|-------|-------|
| Ham   | 4,825 |
| Spam  | 747   |

## ⚙️ How It Works

1. **Load data** — reads `data/spam.csv` and keeps only the label and message columns.
2. **Clean text** — lowercases all text and strips out characters that aren't letters, numbers, spaces, or periods.
3. **Split data** — 80/20 train/test split, stratified by label so both sets keep the same spam/ham ratio.
4. **Vectorize** — converts messages into numerical features using `TfidfVectorizer`.
5. **Train** — fits a `LogisticRegression` model (with `class_weight='balanced'` to account for the class imbalance between ham and spam).
6. **Evaluate** — reports accuracy on the held-out test set.
7. **Try it out** — a small command-line prompt lets you type in your own message and see whether the model flags it as spam.

## 📈 Results

| Metric   | Score  |
|----------|--------|
| Accuracy | ~98.0% |

*(Labels are encoded internally as `ham = 1`, `spam = 0`.)*

## 🧰 Requirements and Quick Start

- Python 3.11 (the version declared in `.python-version`)
- [uv](https://docs.astral.sh/uv/) for installing dependencies from the lockfile

Clone the repository and launch the Streamlit demo:

```bash
git clone https://github.com/awaisalidev13/spam_message_detector.git
cd spam_message_detector
uv sync --locked
uv run --locked streamlit run app.py
```

Streamlit opens the app in your browser. Enter an SMS message and select **Check Message** to classify it. The app loads the included model and vectorizer from its own directory, so no training or local absolute paths are required.

Example inputs to try:

- Spam-like: `WIN a free prize! Text CLAIM now to collect your reward.`
- Ham-like: `Hey, I'll meet you at the library after class.`

The saved artifacts were created with scikit-learn 1.9.0. Use the locked dependencies to avoid model compatibility issues. As with any joblib/pickle file, load artifacts only from a source you trust.

## 🧪 Smoke Test

From the repository root:

```bash
uv run --locked python -m unittest discover -s tests -v
```

The test runs the actual app from a different working directory, checks the two example classifications, and checks blank input.

## 📓 Training notebook

The notebook in `notebook/spam_detector.ipynb` contains data cleaning, training and held-out evaluation. It documents the reported test accuracy; the Streamlit demo does not retrain the model. Some original notebook export cells use an absolute Windows path and should be adjusted if you choose to regenerate artifacts on another machine.

## 🔮 Possible Improvements

- Experiment with other classifiers (Naive Bayes, SVM) or richer text preprocessing (stemming, stopword removal, n-grams).
- Expand automated tests beyond the demo smoke test.

## 📄 License

No license has been specified for this repository yet.
