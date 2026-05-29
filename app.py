from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')

def home():

    df = pd.read_csv("movies.csv")

    movies = df.values.tolist()

    return render_template("index.html", movies=movies)

if __name__ == "__main__":
    app.run(debug=True)