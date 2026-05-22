import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentBasedFilter:
    def __init__(self):
        self.tfidf = TfidfVectorizer(
            stop_words='english',
            max_features=2000,
            ngram_range=(1, 3)
        )
        self.matrix = None
        self.products_df = None
        self.cos_sim = None

    def fit(self, products_df):
        self.products_df = products_df.copy()
        self.products_df['content'] = (
            self.products_df['name'] + ' ' +
            self.products_df['name'] + ' ' +
            self.products_df['name'] + ' ' +
            self.products_df['name'] + ' ' +
            self.products_df['category'] + ' ' +
            self.products_df['category'] + ' ' +
            self.products_df['brand'] + ' ' +
            self.products_df['description']
        )
        self.matrix = self.tfidf.fit_transform(self.products_df['content'])
        self.cos_sim = cosine_similarity(self.matrix, self.matrix)
        print("[✓] Content-Based Filtering trained")

    def recommend_similar(self, product_id, top_n=6):
        idxs = self.products_df.index[
            self.products_df['id'] == product_id].tolist()
        if not idxs:
            return []
        idx = idxs[0]
        scores = sorted(enumerate(self.cos_sim[idx]),
                        key=lambda x: x[1], reverse=True)[1:top_n+1]
        res = self.products_df.iloc[[s[0] for s in scores]].copy()
        res['score'] = [s[1] for s in scores]
        res['explanation'] = "🔍 Similar products based on features"
        return res.to_dict(orient='records')

    def search(self, query, top_n=9, budget_max=None, category=None):
        query_clean = query.strip().lower()
        qv = self.tfidf.transform([query_clean])
        scores = cosine_similarity(qv, self.matrix).flatten()

        df = self.products_df.copy()
        df['score'] = scores

        # Name/category match bonus
        for i, row in df.iterrows():
            name_lower  = str(row['name']).lower()
            desc_lower  = str(row['description']).lower()
            cat_lower   = str(row['category']).lower()
            brand_lower = str(row['brand']).lower()
            bonus = 0.0
            for w in query_clean.split():
                if len(w) < 3:
                    continue
                if w in name_lower:   bonus += 0.40
                if w in cat_lower:    bonus += 0.20
                if w in brand_lower:  bonus += 0.10
                if w in desc_lower:   bonus += 0.05
            if query_clean in name_lower:
                bonus += 0.60
            df.at[i, 'score'] = df.at[i, 'score'] + bonus

        # Filters
        if budget_max:
            df = df[df['price'] <= budget_max]
        if category and category != 'All':
            df = df[df['category'] == category]

        df = df.sort_values('score', ascending=False)

        # Threshold — irrelevant results hatao
        top_score = df.iloc[0]['score'] if len(df) > 0 else 0
        if top_score > 0.15:
            threshold = max(0.05, top_score * 0.15)
            df = df[df['score'] >= threshold]

        df = df.head(top_n)
        df['explanation'] = f"🔎 Matches your search: '{query}'"
        return df.to_dict(orient='records')

    def by_category(self, category, budget_max=None, top_n=9):
        df = self.products_df[
            self.products_df['category'] == category].copy()
        if budget_max:
            df = df[df['price'] <= budget_max]
        df = df.nlargest(top_n, 'rating')
        df['explanation'] = f"📦 Top products in {category}"
        return df.to_dict(orient='records')