import pandas as pd
import random

movies = pd.read_csv("C:/Users/MicahMoore/Desktop/Python Projects/Python Movie Picker/Movies - Sheet1.csv")

# List of all titles
title = movies["Title"].tolist()

# List of all unique genres
genre = movies["Genre"].drop_duplicates().tolist()

# Dictionary mapping genres -> list of titles in that genre
genre_to_titles = movies.groupby("Genre")["Title"].apply(list).to_dict()

def pick_movie():
    # Ask if user wants a genre
    select_random_genre = input("Would you like to pick a specific genre? Yes or No? ").lower()
    
    if select_random_genre == "yes":
        print("Available genres:", ", ".join(genre))
        selected_genre = input("Which genre would you prefer? ").title()  # capitalize nicely
        if selected_genre in genre_to_titles:
            print("Here’s a random", selected_genre, "movie for you:")
            print(random.choice(genre_to_titles[selected_genre]))
        else:
            print("Sorry, that genre is not in your list.")
        return  # exit after genre choice
    
    # If no genre, ask about random movie
    select_random = input("Would you like a random movie from your entire list? Yes or No? ").lower()
    if select_random == "yes":
        print("Here’s a random movie from your shelf:")
        print(random.choice(title))
    else:
        print("Have a Good Day!")

# Run the function
pick_movie()
