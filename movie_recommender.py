import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


# 1. Load movie ratings dataset
data = pd.read_csv("ratings.csv")


# 2. Create user-movie rating matrix
rating_matrix = data.pivot_table(
    index="user_id",
    columns="movie_title",
    values="rating"
)


# 3. Calculate similarity between users
filled_matrix = rating_matrix.fillna(0)

similarity_matrix = cosine_similarity(filled_matrix)

similarity_df = pd.DataFrame(
    similarity_matrix,
    index=rating_matrix.index,
    columns=rating_matrix.index
)


# 4. Create recommendation function
def recommend_movies(user_id, number_of_recommendations=5):

    # Check whether user exists
    if user_id not in rating_matrix.index:
        print("\nUser ID not found!")
        print("Available User IDs:", list(rating_matrix.index))
        return

    # Get similarity scores for selected user
    user_similarities = similarity_df[user_id].drop(user_id)

    # Sort similar users
    similar_users = user_similarities.sort_values(
        ascending=False
    )

    # Get movies already watched by the user
    watched_movies = rating_matrix.loc[user_id].dropna().index

    # Calculate predicted ratings for unseen movies
    predictions = {}

    for movie in rating_matrix.columns:

        if movie not in watched_movies:

            weighted_sum = 0
            similarity_sum = 0

            for other_user, similarity in similar_users.items():

                other_rating = rating_matrix.loc[
                    other_user, movie
                ]

                if pd.notna(other_rating) and similarity > 0:

                    weighted_sum += similarity * other_rating
                    similarity_sum += similarity

            if similarity_sum > 0:
                predictions[movie] = weighted_sum / similarity_sum

    # Sort recommendations by predicted rating
    recommendations = sorted(
        predictions.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Display recommendations
    print("\nPERSONALIZED MOVIE RECOMMENDATIONS")
    print("----------------------------------")
    print("User ID:", user_id)

    if not recommendations:
        print("No recommendations available.")
        return

    for index, (movie, score) in enumerate(
        recommendations[:number_of_recommendations], start=1
    ):
        print(
            f"{index}. {movie} - Predicted Rating: {score:.2f}/5"
        )


# 5. Command-line interface
if __name__ == "__main__":

    print("\nMOVIE RECOMMENDATION SYSTEM")
    print("---------------------------")

    print("Available User IDs:", list(rating_matrix.index))

    try:
        user_input = input("\nEnter User ID: ").strip()
        user_id = int(user_input)

        recommend_movies(user_id)

    except ValueError:
        print("Please enter a valid numeric User ID.")
