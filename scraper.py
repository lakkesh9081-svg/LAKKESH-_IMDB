import requests
import pandas as pd

url = "https://imdb236.p.rapidapi.com/imdb/top250-movies"

headers = {
    "x-rapidapi-key": "YOUR_API_KEY",
    "x-rapidapi-host": "imdb236.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

data = response.json()

movies = []

rank = 1

for movie in data:

    title = movie["primaryTitle"]

    year = movie["startYear"]

    rating = movie["averageRating"]

    movies.append([rank, title, year, rating])

    rank += 1

df = pd.DataFrame(movies, columns=["Rank", "Title", "Year", "Rating"])

df.to_csv("movies.csv", index=False)

print("IMDb Top 250 Movies Scraped Successfully")