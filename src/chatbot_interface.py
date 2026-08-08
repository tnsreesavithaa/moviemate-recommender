from recommender import ContentRecommender

engine = ContentRecommender("../data/movies.csv")
print("Tell me a movie you liked, or type 'quit' to exit.")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "quit":
        break
    results = engine.recommend_similar(user_input)
    if results:
        print("Bot: You might also like:", ", ".join(results))
    else:
        print("Bot: I don't recognize that title — try another.")