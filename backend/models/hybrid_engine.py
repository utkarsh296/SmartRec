import pandas as pd
import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.collaborative_filter import CollaborativeFilter
from backend.models.content_filter import ContentBasedFilter
from backend.models.emotion_budget import EmotionBudgetModule


class HybridEngine:
    def __init__(self):
        self.cf = CollaborativeFilter()
        self.cbf = ContentBasedFilter()
        self.em = EmotionBudgetModule()
        self.products_df = self.users_df = self.ratings_df = None
        self.is_trained = False

    def load(self, data_dir="data/raw"):
        self.products_df = pd.read_csv(f"{data_dir}/products.csv")
        self.users_df    = pd.read_csv(f"{data_dir}/users.csv")
        self.ratings_df  = pd.read_csv(f"{data_dir}/ratings.csv")
        print(f"[✓] {len(self.products_df)} products | {len(self.users_df)} users | {len(self.ratings_df)} ratings")

    def train(self):
        self.cf.fit(self.ratings_df, self.products_df)
        self.cbf.fit(self.products_df)
        self.is_trained = True
        print("[✓] Hybrid Engine ready!")

    # ── Main recommend ──────────────────────────────────────────
    def recommend(self, user_id=None, product_id=None, query=None,
                  mood_text=None, budget=None, category=None, top_n=9):

        mood, mood_msg = self.em.detect(mood_text or "")
        recs = []

        if query:
            bmax = self.em.budget_max(budget) if budget else None
            r = self.cbf.search(query, top_n=top_n, budget_max=bmax, category=category)
            for p in r: p['source'] = 'search'
            recs += r

        if user_id:
            r = self.cf.recommend_for_user(user_id, top_n=top_n)
            for p in r: p['source'] = 'collaborative'
            recs += r

        if product_id:
            r = self.cbf.recommend_similar(product_id, top_n=6)
            for p in r: p['source'] = 'content'
            recs += r

        # Fallback
        if not recs:
            df = self.products_df.copy()
            if category and category != 'All':
                df = df[df['category'] == category]
            if budget:
                lo, hi = 0, self.em.budget_max(budget)
                df = df[(df['price'] >= lo) & (df['price'] <= hi)]
            fallback = df.nlargest(top_n, 'rating').to_dict(orient='records')
            for p in fallback:
                p['source'] = 'popular'
                p['explanation'] = "🔥 Trending & top-rated"
            recs = fallback

        # Deduplicate
        seen, unique = set(), []
        for p in recs:
            if p['id'] not in seen:
                seen.add(p['id'])
                unique.append(p)

        # Mood boost
        unique = self.em.boost_mood(unique, mood)

        # Budget filter (post)
        if budget:
            unique = self.em.filter_budget(unique, budget)

        # XAI
        final = unique[:top_n]
        for p in final:
            p['xai'] = self._xai(p)

        return {"recommendations": final, "mood": mood, "mood_message": mood_msg, "total": len(final)}

    def _xai(self, p):
        src = p.get('source', '')
        mm  = p.get('mood_match', False)
        parts = []
        if src == 'collaborative': parts.append("👥 Based on users like you")
        elif src == 'content':     parts.append("🔍 Similar to viewed item")
        elif src == 'search':      parts.append("🔎 Matches your search")
        elif src == 'popular':     parts.append("🔥 Trending product")
        if mm:                     parts.append("😊 Matches your mood")
        return " | ".join(parts) or "⭐ Recommended for you"

    # ── Helpers ────────────────────────────────────────────────
    def categories(self):
        return ["All"] + sorted(self.products_df['category'].unique())

    def users(self):
        return self.users_df.to_dict(orient='records')

    def all_products(self, category=None):
        df = self.products_df
        if category and category != 'All':
            df = df[df['category'] == category]
        return df.to_dict(orient='records')

    def product(self, pid):
        r = self.products_df[self.products_df['id'] == pid]
        return r.iloc[0].to_dict() if not r.empty else None
