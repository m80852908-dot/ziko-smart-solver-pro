import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-before-deploying")

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify({"service": "ZIKO SMART SOLVER PRO", "status": "ok"})

@app.post("/ask")
def ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({"ok": False, "message": "اكتب السؤال أولاً."}), 400

    # سيتم ربط محرك الذكاء الاصطناعي في مرحلة لاحقة.
    return jsonify({
        "ok": True,
        "question": question,
        "message": "وصل سؤالك بنجاح. سيتم ربط محرك الشرح الذكي في المرحلة التالية."
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
