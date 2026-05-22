EMOTION_MAP = {
    "happy":      {"keywords": ["happy","excited","celebrate","party","fun","joy","great","amazing"],      "categories": ["Fashion","Beauty","Electronics"],         "msg": "😊 You seem happy! Great picks to celebrate!"},
    "stressed":   {"keywords": ["stressed","stress","anxious","anxiety","tired","exhausted","overwhelmed"], "categories": ["Sports","Books","Beauty"],                 "msg": "😤 Feeling stressed? Here are calming picks."},
    "productive": {"keywords": ["productive","focus","work","study","coding","learn","office","desk"],      "categories": ["Electronics","Books"],                    "msg": "💻 Productivity mode ON! Tools to boost your focus."},
    "fitness":    {"keywords": ["fitness","workout","gym","exercise","run","training","health","sport"],    "categories": ["Sports","Electronics"],                   "msg": "🏋️ Fitness goals! Here's what you need."},
    "sad":        {"keywords": ["sad","lonely","bored","unhappy","depressed","down","feeling low"],        "categories": ["Books","Home & Kitchen","Beauty"],        "msg": "😔 Need some comfort? These might help!"},
    "gifting":    {"keywords": ["gift","present","birthday","anniversary","someone","friend","surprise"],   "categories": ["Electronics","Fashion","Beauty"],         "msg": "🎁 Shopping for someone special? Great choices!"},
    "budget":     {"keywords": ["cheap","affordable","budget","save","discount","under","less than"],      "categories": ["Books","Fashion","Home & Kitchen"],       "msg": "💰 Budget-friendly picks just for you!"},
}

BUDGET_RANGES = {"low": (0, 999), "medium": (1000, 4999), "high": (5000, 999999)}


class EmotionBudgetModule:
    def detect(self, text: str):
        t = text.lower()
        best, best_score = "neutral", 0
        for emo, data in EMOTION_MAP.items():
            score = sum(1 for kw in data["keywords"] if kw in t)
            if score > best_score:
                best, best_score = emo, score
        if best == "neutral":
            return "neutral", "🛍️ Here are our top recommendations for you!"
        return best, EMOTION_MAP[best]["msg"]

    def preferred_categories(self, mood):
        return EMOTION_MAP.get(mood, {}).get("categories", [])

    def budget_max(self, label):
        return BUDGET_RANGES.get(label, (0, 999999))[1]

    def budget_min(self, label):
        return BUDGET_RANGES.get(label, (0, 0))[0]

    def filter_budget(self, products, label):
        lo, hi = BUDGET_RANGES.get(label, (0, 999999))
        return [p for p in products if lo <= p['price'] <= hi]

    def boost_mood(self, products, mood):
        preferred = self.preferred_categories(mood)
        out = []
        for p in products:
            p = dict(p)
            p['mood_match'] = p.get('category') in preferred
            if p['mood_match'] and mood != 'neutral':
                p['explanation'] = p.get('explanation', '') + f" | 😊 Matches your {mood} mood"
            out.append(p)
        out.sort(key=lambda x: x['mood_match'], reverse=True)
        return out
