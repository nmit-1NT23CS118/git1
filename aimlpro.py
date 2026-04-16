import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# ---------------- LOAD DATA ---------------- #
df = pd.read_csv("project/movies.csv")
df.fillna("", inplace=True)

# Combine features
df["combined"] = (
    df["genre"] + " " +
    df["cast"] + " " +
    df["description"] + " " +
    df["rating"].astype(str)
)

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words='english')
matrix = vectorizer.fit_transform(df["combined"])


# ---------------- GENRE LIST ---------------- #
genres = {
    1: "Action",
    2: "Sci-Fi",
    3: "Crime",
    4: "Adventure",
    5: "Romance",
    6: "Drama",
    7: "Thriller",
   
}


# ---------------- CAST LIST ---------------- #

cast_list = {
    1: "Aamir Khan",
    2: "R Madhavan",
    3: "Sharman Joshi",
    4: "Sakshi Tanwar",
    5: "Brad Pitt",
    6: "Edward Norton",
    7: "Christian Bale",
    8: "Heath Ledger",
    9: "Aaron Eckhart",
    10: "Joaquin Phoenix",
    11: "Robert De Niro",
    12: "Keanu Reeves",
    13: "Laurence Fishburne",
    14: "Leonardo DiCaprio",
    15: "Joseph Gordon-Levitt",
    16: "Elliot Page",
    17: "Kate Winslet",
    18: "Matthew McConaughey",
    19: "Anne Hathaway",
    20: "Jessica Chastain",
    21: "Prabhas",
    22: "Anushka Shetty",
    23: "Rana Daggubati",
    24: "Tamannaah",
    25: "Ram Charan",
    26: "Jr NTR",
    27: "Alia Bhatt",
    28: "Robert Downey Jr",
    29: "Chris Evans",
    30: "Scarlett Johansson",
    31: "Russell Crowe",
    32: "Sam Worthington",
    33: "Zoe Saldana",
    34: "Song Kang-ho",
    35: "Lee Sun-kyun",
    36: "Tim Robbins",
    37: "Morgan Freeman",
    38: "Tom Hanks",
    39: "Robin Wright",
    40: "Yash",
    41: "Sanjay Dutt",
    42: "Srinidhi Shetty"
}


# ---------------- DISPLAY FUNCTION ---------------- #
def print_movie_box(movie):
    print("--------------------------------------------------")
    print(f"🎬 Name       : {movie['name']}")
    print(f"🎭 Genre      : {movie['genre']}")
    print(f"⭐ Rating     : {movie['rating']}")
    print(f"👤 Cast       : {movie['cast']}")
    print(f"📝 Description: {movie['description']}")
    print("--------------------------------------------------\n")


# ---------------- RECOMMEND BY GENRE ---------------- #
def recommend_by_genre():
    print("\nAvailable Genres:\n")

    for num, genre in genres.items():
        print(f"{num}. {genre:<12}", end="")

        if num % 4 == 0:
            print() 

    print("\n")

    try:
        choice = int(input("Select Genre Number: "))

        if choice not in genres:
            print("❌ Invalid Genre Number!")
            return

        selected_genre = genres[choice]

        results = df[df["genre"].str.contains(selected_genre, case=False)]

        print(f"\n🎯 Recommendations for Genre: {selected_genre}\n")

        for _, row in results.head(5).iterrows():
            print_movie_box(row)

    except ValueError:
        print("❌ Please Enter Valid Number!")


# ---------------- RECOMMEND BY RATING ---------------- #
def recommend_by_rating():
    try:
        rating = float(input("Enter Preferred Rating (0-10): "))

        # Convert rating column to numeric if not already
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

        # Recommend movies closest to entered rating
        df["rating_diff"] = abs(df["rating"] - rating)

        results = df.sort_values(by="rating_diff")

        print(f"\n🎯 Movies Matching Rating Preference: {rating}\n")

        for _, row in results.head(5).iterrows():
            print_movie_box(row)

        # Remove temporary helper column
        df.drop(columns=["rating_diff"], inplace=True)

    except ValueError:
        print("❌ Please Enter Valid Rating!")

# ---------------- RECOMMEND BY CAST ---------------- #
def recommend_by_cast():
    print("\nAvailable Cast Options:\n")

    for num, cast in cast_list.items():
        print(f"{num}. {cast}")

    print()

    try:
        choice = int(input("Select Cast Number: "))

        if choice not in cast_list:
            print("❌ Invalid Cast Number!")
            return

        selected_cast = cast_list[choice]

        results = df[df["cast"].str.contains(selected_cast, case=False)]

        print(f"\n🎯 Recommendations for Cast:\n{selected_cast}\n")

        for _, row in results.head(5).iterrows():
            print_movie_box(row)

    except ValueError:
        print("❌ Please Enter Valid Number!")


# ---------------- MAIN LOOP ---------------- #
print("==================================================")
print("|          🎬 MOVIE RECOMMENDATION SYSTEM         |")
print("==================================================")

while True:
    print("\nChoose Recommendation Type:")
    print("1. Based on Genre")
    print("2. Based on Rating")
    print("3. Based on Cast")
    print("4. Exit")

    choice = input("Enter Choice (1/2/3/4): ")

    if choice == "1":
        recommend_by_genre()

    elif choice == "2":
        recommend_by_rating()

    elif choice == "3":
        recommend_by_cast()

    elif choice == "4":
        print("👋 Exiting... Thank You!")
        break

    else:
        print("❌ Invalid Choice! Try Again.")