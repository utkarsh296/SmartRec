"""SmartRec v2 — Entry Point"""
import os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
os.chdir(BASE)   # ensure relative paths work

def main():
    print("""
╔══════════════════════════════════════════════╗
║       SmartRec v2 — Hybrid AI Recommender    ║
║   CF · CBF · NLP · Emotion AI · XAI · Budget ║
╚══════════════════════════════════════════════╝""")

    # Generate data if missing
    if not os.path.exists(os.path.join(BASE, "data", "raw", "products.csv")):
        print("\n[•] Generating sample data...")
        from data.generate_data import generate_data
        generate_data(os.path.join(BASE, "data", "raw"))

    from backend.api.app import app, engine, ensure_trained
    ensure_trained()

    print(f"\n✅  SmartRec v2 is LIVE →  http://127.0.0.1:5000")
    print("   Press Ctrl+C to stop\n")
    app.run(debug=False, host="0.0.0.0", port=5000)

if __name__ == "__main__":
    main()
#python -m venv venv
#venv\Scripts\activate