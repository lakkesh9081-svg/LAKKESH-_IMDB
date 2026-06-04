from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Chrome Options
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Browser open ஆகாமல் run ஆகும்

# Launch Chrome
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# IMDb Top 250 URL
url = "https://www.imdb.com/chart/top/"
driver.get(url)

# Wait for page to load
time.sleep(5)

# Get movie rows
movies = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

ranks = []
movie_names = []
years = []
ratings = []

for index, movie in enumerate(movies, start=1):
    try:
        title = movie.find_element(By.TAG_NAME, "h3").text

        metadata = movie.find_elements(By.CLASS_NAME, "cli-title-metadata-item")
        year = metadata[0].text if len(metadata) > 0 else "N/A"

        rating = movie.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text

        ranks.append(index)
        movie_names.append(title)
        years.append(year)
        ratings.append(rating)

    except Exception as e:
        print("Error:", e)

# Create DataFrame
df = pd.DataFrame({
    "Rank": ranks,
    "Movie Title": movie_names,
    "Year": years,
    "IMDb Rating": ratings
})

# Save to Excel
excel_file = "IMDb_Top250_Movies.xlsx"
df.to_excel(excel_file, index=False)

print(f"Excel file saved successfully: {excel_file}")

# Close browser
driver.quit()