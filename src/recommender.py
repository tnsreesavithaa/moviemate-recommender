import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ContentRecommender:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self.df["genres_clean"] = self.df["genres"].str.replace("|", " ", regex=False)
        self.df["tags_clean"] = self.df["tags"].str.replace("|", " ", regex=False)

        self.genre_vectorizer = TfidfVectorizer()
        self.tag_vectorizer = TfidfVectorizer()
        self.genre_matrix = self.genre_vectorizer.fit_transform(self.df["genres_clean"])
        self.tag_matrix = self.tag_vectorizer.fit_transform(self.df["tags_clean"])
        self.genre_sim = cosine_similarity(self.genre_matrix)
        self.tag_sim = cosine_similarity(self.tag_matrix)

        self.title_to_index = {t.lower(): i for i, t in enumerate(self.df["title"])}

    def recommend_similar(self, title, top_n=5):
        key = title.lower().strip()
        if key not in self.title_to_index:
            return None
        idx = self.title_to_index[key]
        sim = (0.6 * self.genre_sim[idx]) + (0.4 * self.tag_sim[idx])
        scores = [(i, s) for i, s in enumerate(sim) if i != idx]
        scores.sort(key=lambda x: x[1], reverse=True)
        return [self.df.iloc[i]["title"] for i, s in scores[:top_n]]

if __name__ == "__main__":
    engine = ContentRecommender("../data/movies.csv")
    print(engine.recommend_similar("The Silent Horizon"))