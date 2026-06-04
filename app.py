from flask import Flask, render_template, send_file
import pandas as pd
from io import BytesIO

app = Flask(__name__)

@app.route('/')

def home():

    df = pd.read_csv("movies.csv")

    movies = df.values.tolist()

    return render_template("index.html", movies=movies)

@app.route('/download-excel')

def download_excel():

    df = pd.read_csv("movies.csv")
    output = BytesIO()

    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='IMDb Top 250')

    output.seek(0)

    return send_file(
        output,
        as_attachment=True,
        download_name='IMDb_Top250_Movies.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

if __name__ == "__main__":
    app.run(debug=True)