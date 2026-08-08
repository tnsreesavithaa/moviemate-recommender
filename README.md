\# MovieMate - Content-Based Movie Recommender



A simple recommendation system that suggests movies based on genre and tag similarity, accessed through a chatbot-style command line interface.



\## How it works

Movies are compared using TF-IDF and cosine similarity on their genres and tags. When you name a movie you like, the system returns the most similar titles from the catalog.



\## Setup

pip install pandas scikit-learn



\## Run the chatbot

cd src

python chatbot\_interface.py



\## Run the tests

cd src

python test\_recommender.py

