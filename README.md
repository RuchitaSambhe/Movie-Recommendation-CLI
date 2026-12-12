# Movie Recommendation System CLI

## Project Overview

This project is a command-line movie recommendation system developed using Python and Pandas.

It accepts a User ID and provides personalized movie suggestions based on the ratings and preferences of similar users.

The project uses User-Based Collaborative Filtering and Cosine Similarity to recommend movies.

## Objectives

- Store movie ratings from multiple users.
- Accept a User ID through the command line.
- Identify users with similar movie preferences.
- Predict ratings for movies not yet watched by the selected user.
- Generate personalized movie recommendations.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

## Recommendation Technique

**User-Based Collaborative Filtering**

The system calculates similarity between users using Cosine Similarity. It then uses ratings from similar users to estimate the selected user's interest in movies they have not rated.

## Project Structure

```text
Movie-Recommendation-CLI/
├── movie_recommender.py
├── ratings.csv
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install pandas numpy scikit-learn
```

## How to Run

Run the application:

```bash
python movie_recommender.py
```

Enter a valid User ID when prompted.

The system displays personalized movie recommendations with predicted ratings.

## Dataset

The project uses a sample movie ratings dataset containing:

- User ID
- Movie Title
- Rating

Ratings range from 1 to 5.

## Output

The application displays:

- Available User IDs.
- Selected User ID.
- Recommended movie titles.
- Predicted movie ratings.

## Conclusion

This project demonstrates how collaborative filtering and cosine similarity can be used to build a personalized movie recommendation system through a command-line interface.
