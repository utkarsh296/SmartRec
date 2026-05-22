"""SmartRec v2 — Flask API"""
import os, sys
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, BASE)

from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from backend.models.hybrid_engine import HybridEngine

TMPL = os.path.join(BASE, 'frontend', 'templates')
STAT = os.path.join(BASE, 'frontend', 'static')

app = Flask(__name__, template_folder=TMPL, static_folder=STAT)
CORS(app)

engine = HybridEngine()


def ensure_trained():
    if not engine.is_trained:
        engine.load(os.path.join(BASE, 'data', 'raw'))
        engine.train()


@app.before_request
def _setup():
    ensure_trained()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/recommend", methods=["POST"])
def recommend():
    d = request.get_json() or {}
    uid = int(d['user_id']) if d.get('user_id') else None
    pid = int(d['product_id']) if d.get('product_id') else None
    return jsonify(engine.recommend(
        user_id=uid, product_id=pid,
        query=d.get('query'), mood_text=d.get('mood_text'),
        budget=d.get('budget'), category=d.get('category'),
        top_n=int(d.get('top_n', 9))
    ))


@app.route("/api/products")
def products():
    cat = request.args.get('category')
    return jsonify({"products": engine.all_products(cat)})


@app.route("/api/categories")
def categories():
    return jsonify({"categories": engine.categories()})


@app.route("/api/users")
def users():
    return jsonify({"users": engine.users()})


@app.route("/api/product/<int:pid>")
def product_detail(pid):
    p = engine.product(pid)
    if not p:
        return jsonify({"error": "not found"}), 404
    similar = engine.recommend(product_id=pid, top_n=4)
    return jsonify({"product": p, "similar": similar["recommendations"]})


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "trained": engine.is_trained,
                    "products": len(engine.products_df) if engine.is_trained else 0})


if __name__ == "__main__":
    ensure_trained()
    app.run(debug=False, host="0.0.0.0", port=5000)
