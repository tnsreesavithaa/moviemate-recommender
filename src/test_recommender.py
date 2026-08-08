from recommender import ContentRecommender

def test_no_self_recommendation():
    engine = ContentRecommender("../data/movies.csv")
    results = engine.recommend_similar(engine.df.iloc[0]["title"])
    assert engine.df.iloc[0]["title"] not in results
    print("PASS: movie does not recommend itself")

def test_unknown_title_returns_none():
    engine = ContentRecommender("../data/movies.csv")
    results = engine.recommend_similar("Not A Real Movie")
    assert results is None
    print("PASS: unknown title handled gracefully")

if __name__ == "__main__":
    test_no_self_recommendation()
    test_unknown_title_returns_none()
    print("All tests passed.")