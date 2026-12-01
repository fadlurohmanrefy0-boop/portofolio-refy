import os
import re
import pickle

BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE, "model", "model_hybrid_kamisan.h5")
TOKENIZER_PATH = os.path.join(BASE, "model", "tokenizer_kamisan.pickle")
LABELS = ["Negatif", "Netral", "Positif"]

SLANG = {
    "yg": "yang", "ga": "tidak", "gak": "tidak", "enggak": "tidak", "g": "tidak",
    "kalo": "kalau", "kl": "kalau", "klo": "kalau", "dgn": "dengan", "dr": "dari",
    "bgt": "banget", "bener": "benar", "udah": "sudah", "udh": "sudah", "sdh": "sudah",
    "gw": "saya", "gue": "saya", "gua": "saya", "lu": "kamu", "lo": "kamu",
    "gpp": "tidak apa apa", "gapapa": "tidak apa apa", "ajg": "anjing", "bgst": "bangsat",
    "wowok": "prabowo", "wowo": "prabowo", "mulyono": "jokowi", "wiwi": "jokowi",
    "krn": "karena", "tp": "tapi", "tpi": "tapi", "trs": "terus", "jd": "jadi",
    "utk": "untuk", "cmn": "cuma", "pd": "pada", "jg": "juga", "sm": "sama",
    "hr": "hari", "rame": "ramai",
}

_s = {"ready": False, "error": None}


def load():
    """Muat model sekali saja. Aman dipanggil berulang."""
    if _s["ready"] or _s["error"]:
        return
    try:
        from tensorflow.keras.models import load_model
        from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

        _s["model"] = load_model(MODEL_PATH, compile=False)
        with open(TOKENIZER_PATH, "rb") as f:
            _s["tok"] = pickle.load(f)
        _s["stemmer"] = StemmerFactory().create_stemmer()
        _s["maxlen"] = int(_s["model"].input_shape[1])
        _s["ready"] = True
    except Exception as e:  # tensorflow belum terpasang, file hilang, dll.
        _s["error"] = f"{type(e).__name__}: {e}"


def error():
    return _s["error"]


def preprocess(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)
    text = re.sub(r"\@\w+|\#", "", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = " ".join(SLANG.get(w, w) for w in text.split())
    return _s["stemmer"].stem(text)


def predict(text):
    """Kembalikan dict hasil, atau None kalau model belum bisa dimuat."""
    load()
    if not _s["ready"]:
        return None
    from tensorflow.keras.preprocessing.sequence import pad_sequences

    clean = preprocess(text)
    seq = _s["tok"].texts_to_sequences([clean])
    x = pad_sequences(seq, maxlen=_s["maxlen"], padding="post")
    probs = _s["model"].predict(x, verbose=0)[0]
    i = int(probs.argmax())
    return {
        "label": LABELS[i],
        "confidence": round(float(probs[i]) * 100, 1),
            "cleaned_text": clean,
    }