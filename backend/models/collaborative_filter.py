import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class CollaborativeFilter:
    def __init__(self):
        self.user_item_matrix = None
        self.user_sim_df = None
        self.item_sim_df = None
        self.products_df = None
        self.ratings_df = None

    def fit(self, ratings_df, products_df):
        self.ratings_df = ratings_df
        self.products_df = products_df
        self.user_item_matrix = ratings_df.pivot_table(
            index='user_id', columns='product_id', values='rating').fillna(0)
        us = cosine_similarity(self.user_item_matrix)
        ism = cosine_similarity(self.user_item_matrix.T)
        self.user_sim_df = pd.DataFrame(us, index=self.user_item_matrix.index,
                                        columns=self.user_item_matrix.index)
        self.item_sim_df = pd.DataFrame(ism, index=self.user_item_matrix.columns,
                                        columns=self.user_item_matrix.columns)
        print("[✓] Collaborative Filtering trained")

    def recommend_for_user(self, user_id, top_n=6):
        if user_id not in self.user_item_matrix.index:
            return self._popular(top_n)
        similar_users = self.user_sim_df[user_id].sort_values(ascending=False)[1:8].index
        rated = set(self.ratings_df[self.ratings_df['user_id'] == user_id]['product_id'])
        scores = {}
        for su in similar_users:
            w = self.user_sim_df.loc[user_id, su]
            for _, row in self.ratings_df[self.ratings_df['user_id'] == su].iterrows():
                pid = row['product_id']
                if pid not in rated:
                    scores[pid] = scores.get(pid, 0) + row['rating'] * w
        if not scores:
            return self._popular(top_n)
        top = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
        ids = [p[0] for p in top]
        res = self.products_df[self.products_df['id'].isin(ids)].copy()
        res['score'] = res['id'].map(dict(top))
        res['explanation'] = "👥 Recommended based on similar users' preferences"
        return res.to_dict(orient='records')

    def recommend_similar_items(self, product_id, top_n=5):
        if product_id not in self.item_sim_df.index:
            return []
        sim = self.item_sim_df[product_id].sort_values(ascending=False)[1:top_n+1]
        res = self.products_df[self.products_df['id'].isin(sim.index.tolist())].copy()
        res['explanation'] = "🔗 Users who liked this also liked these"
        return res.to_dict(orient='records')

    def _popular(self, top_n):
        res = self.products_df.nlargest(top_n, 'rating').copy()
        res['explanation'] = "⭐ Top rated products"
        return res.to_dict(orient='records')
