"""
    Group 79 - Mewvies
    CS340 Project Step 3, Fall 2026
    Felix Chavez and Edgar Montalvo Macuixtle
    Date: 11-05-2026

    cli.py:
    This file is the python test/driver application.

    It establishes a connection with the database, imports the application-tier class,
    and calls every method in the application-tier. The output is then displayed to demonstrate
    successful execution.

    Citation:
        Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
        Used for creating a function that neatly displays into a table the resulting data from the
        application-tier interface.

        Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
        Used for creating a function that tells the user if resetting the database was successful
        or failed.
"""

from db_connector import create_connection, close_connection
from mewvies import Mewvies_queries


# ---------------------------------------
# Helper function to display data
# ---------------------------------------
# Citation for the following function:
# Date: 11/03/2026
# Copied from:
# Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
# https://claude.ai
# Prompt: "Create a function in python that neatly displays the MySQL output [(id,...)...] into a table."
# ---------------------------------------


def display_table(columns, rows):
    """Display query results in a neatly formatted table."""

    # Convert all values to strings
    formatted_rows = []

    for row in rows:
        formatted_row = []

        for value in row:
            if value is None:
                formatted_row.append("NULL")
            else:
                formatted_row.append(str(value))

        formatted_rows.append(formatted_row)

    # Calculate the width of each column
    widths = []

    for i in range(len(columns)):
        width = len(columns[i])

        for row in formatted_rows:
            if len(row[i]) > width:
                width = len(row[i])

        widths.append(width)

    # Calculate table width
    table_width = sum(widths) + (3 * (len(columns) - 1))

    print("=" * table_width)

    # Print column headers
    header = " | ".join(
        columns[i].ljust(widths[i])
        for i in range(len(columns))
    )

    print(header)
    print("-" * table_width)

    # Print table rows
    for row in formatted_rows:
        line = " | ".join(
            row[i].ljust(widths[i])
            for i in range(len(columns))
        )
        print(line)

    print("-" * table_width)
    print("Total rows:", len(rows))


def main():

    # Establish the database connection
    conn, cursor = create_connection()
    if conn is None or cursor is None:
        print("Could not connect to the database.")
        return

    try:
        queries = Mewvies_queries(cursor, conn)

        # ---------------------------------------
        # Citation for the following function:
        # Date: 11/23/2026
        # Copied from:
        # Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
        # https://claude.ai
        # Prompt: "Add a call to reset_database in cli.py so the reset runs before the tests. "
        # ---------------------------------------

        print("\n--- reset_database() ---")
        if queries.reset_database():
            print("Database reset to sample data.")
        else:
            print("Reset failed. Check the error above.")
            return

        # ---------------------------------------
        # Read: SELECT queries
        # ---------------------------------------
        print("\n--- get_all_users() ---")
        display_table(
            ["userID", "firstName", "lastName", "userName",
             "email", "dateCreated", "totalReviews"],
            queries.get_all_users()
        )

        print("\n--- get_user_profile(userName) ---")
        profile = queries.get_user_profile("PabloHoney")

        display_table(
            ["userID", "userName", "email", "dateCreated", "totalReviews"],
            [profile]
        )

        print("\n--- get_user_reviews(userName) ---")
        display_table(
            ["movieName", "spoilerAlert", "reviewContent", "rating", "dateCreated"],
            queries.get_user_reviews("PabloHoney")
        )

        print("\n--- get_all_movies() ---")
        display_table(
            ["movieID", "movieName", "releaseDate",
             "totalReviews", "averageRating"],
            queries.get_all_movies()
        )

        print("\n--- get_movie_by_id(movieID) ---")
        movie = queries.get_movie_by_id(1)
        display_table(cursor.column_names, [movie] if movie else [])

        print("\n--- get_movie_info(movieID) ---")
        movie = queries.get_movie_info(1)

        display_table(
            ["movieID", "movieName", "releaseDate",
             "totalReviews", "averageRating"],
            [movie]
        )

        print("\n--- get_all_reviews() ---")
        display_table(
            ["reviewID", "userName", "movieName", "spoilerAlert",
             "reviewContent", "rating", "dateCreated"],
            queries.get_all_reviews()
        )

        print("\n--- get_movie_reviews(movieID) ---")
        display_table(
            ["userName", "spoilerAlert", "reviewContent",
             "rating", "dateCreated"],
            queries.get_movie_reviews(1)
        )

        print("\n--- get_all_genres() ---")
        display_table(
            ["genreID", "genreName", "totalMovies"],
            queries.get_all_genres()
        )

        print("\n--- get_genre_by_id(genreID) ---")
        genre = queries.get_genre_by_id(1)
        display_table(cursor.column_names, [genre] if genre else [])

        print("\n--- get_movies_by_genre(genreID) ---")
        display_table(
            ["movieID", "movieName", "releaseDate",
             "totalReviews", "averageRating"],
            queries.get_movies_by_genre(1)
        )

        print("\n--- get_all_movieGenres() ---")
        display_table(
            ["movieGenresID", "movieName", "genreName"],
            queries.get_all_movieGenres()
        )

        # --------------------------------------------
        # CREATE, UPDATE, DELETE queries
        # --------------------------------------------
        movies = queries.get_all_movies()
        genres = queries.get_all_genres()

        movieID = movies[0][0]
        genreID = genres[0][0]

        print("\n--- add_movie_genre(movieID, genreID) ---")
        result = queries.add_movie_genre(movieID, genreID)
        print("Rows inserted:", result)

        # Retrieve the ID of the newly inserted relationship
        movieGenresID = queries.get_movie_genre_id(movieID, genreID)

        display_table(
            ["movieGenresID", "movieName", "genreName"],
            queries.get_all_movieGenres()
        )

        # Get another movie and genre for the update
        updateMovieID = movies[0][0]
        updateGenreID = genres[1][0]

        print("\n--- update_movie_genre(movieGenresID, movieID, genreID) ---")
        result = queries.update_movie_genre(
            movieGenresID, updateMovieID, updateGenreID
        )
        print("Rows updated:", result)

        display_table(
            ["movieGenresID", "movieName", "genreName"],
            queries.get_all_movieGenres()
        )

        print("\n--- delete_movie_genre(movieGenresID) ---")
        result = queries.delete_movie_genre(movieGenresID)
        print("Rows deleted:", result)

        display_table(
            ["movieGenresID", "movieName", "genreName"],
            queries.get_all_movieGenres()
        )

        # Extra test for edge cases recommended from our Step 3 Reviews

        # --------------------------------------------
        # Test invalid IDs
        # --------------------------------------------
        print("\n--- get_movie_by_id(invalid ID) ---")
        print("Result:", queries.get_movie_by_id(-1))

        print("\n--- get_genre_by_id(invalid ID) ---")
        print("Result:", queries.get_genre_by_id(-1))

        print("\n--- get_movie_genre_id(invalid IDs) ---")
        print("Result:", queries.get_movie_genre_id(-1, -1))

        # --------------------------------------------
        # Test duplicate CREATE
        # --------------------------------------------
        print("\n--- add_movie_genre(duplicate relationship) ---")
        result = queries.add_movie_genre(1, 3)
        print("Rows inserted:", result)

        # --------------------------------------------
        # Test invalid IDs for UPDATE
        # --------------------------------------------
        print("\n--- update_movie_genre(invalid movie ID) ---")
        result = queries.update_movie_genre(3, -1, 1)
        print("Rows updated:", result)

    finally:
        # Close the connection to the database
        close_connection(conn, cursor)


if __name__ == "__main__":
    main()
