"""
    Group 79 - Mewvies
    CS340 Project Step 3, Fall 2026
    Felix Chavez and Edgar Montalvo Macuixtle
    Date: 11-23-2026

    mewvies.py:
    This file is the Python Application-Tier code that defines
    the class implementing the application-tier interface.

    Citation:
        Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
        Used for reviewing SQL query syntax to get the average rating of a movie and for
        debugging database joins. Finally, I also asked for help creating my try-except blocks,
        for which is recommended using _rollback for the CUD operations as well.

    Citation:
        Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
        Used for converting the Insert, Update, and Delete function to use PL/SQL instead of bare
        SQL and writing the reset_database function.

"""

import mysql.connector


class Mewvies_queries(object):
    """
    Python app that queries relationships in mewvies_db

    AI usage:
        - How to find the average rating of a movie in MySQL
    """

    def __init__(self, cursor, connection=None):
        self.cursor = cursor
        self.connection = connection

    def _commit(self):
        """Commit if a connection object was provided."""
        if self.connection is not None:
            self.connection.commit()

    def _rollback(self):
        """Rollback if a connection object was provided."""
        if self.connection is not None:
            try:
                self.connection.rollback()
            except mysql.connector.Error as e:
                print("Error rolling back transaction:", e)

# ---------------------------------------
# Citation for the following function:
# Date: 11/23/2026
# Copied from:
# Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
# https://claude.ai
# Prompt: "Create a function in python that resets the schema and all sample data ."
# ---------------------------------------

# ---------------------------------------
# Resets calling the PLSQL.sql file dropping and reloading every table
# ---------------------------------------

    # Resets every table
    def reset_database(self):
        """Resets the schema and sample data using sp_reset_database."""
        try:
            self.cursor.callproc('sp_reset_database')
            self._commit()
            return True
        except mysql.connector.Error as e:
            print("Error resetting database:", e)
            self._rollback()
            return False

    # ---------------------------------------
    # Read: SELECT queries
    # ---------------------------------------

    # Users
    def get_all_users(self):
        """ Get all users from the Users table """
        cursor = self.cursor

        sql = """
            SELECT
                Users.userID,
                Users.firstName,
                Users.lastName,
                Users.userName,
                Users.email,
                Users.dateCreated,
                COUNT(Reviews.reviewID) AS totalReviews
            FROM Users
            LEFT JOIN Reviews ON Users.userID = Reviews.userID
            GROUP BY
                Users.userID,
                Users.firstName,
                Users.lastName,
                Users.userName,
                Users.email,
                Users.dateCreated
            ORDER BY Users.userID
        """

        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving users:", e)
            return None

    def get_user_profile(self, userName):
        """ Get a user's profile by username """
        cursor = self.cursor

        sql = """
            SELECT
                Users.userID,
                Users.userName,
                Users.email,
                Users.dateCreated,
                COUNT(Reviews.reviewID) AS totalReviews
            FROM Users
            LEFT JOIN Reviews ON Users.userID = Reviews.userID
            WHERE Users.userName = %s
            GROUP BY
                Users.userID,
                Users.userName,
                Users.email,
                Users.dateCreated
        """

        try:
            cursor.execute(sql, (userName,))
            results = cursor.fetchone()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving user profile:", e)
            return None

    # Movies
    def get_all_movies(self):
        """ Get all movies from the Movies table """
        cursor = self.cursor

        sql = """
            SELECT
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate,
                COUNT(Reviews.reviewID) AS totalReviews,
                ROUND(AVG(Reviews.rating), 1) AS averageRating
            FROM Movies
            LEFT JOIN Reviews ON Movies.movieID = Reviews.movieID
            GROUP BY
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate
            ORDER BY Movies.movieName
        """

        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving movies:", e)
            return None

    def get_movie_by_id(self, movieID):
        """ Gets a movie by its ID """
        query = "SELECT * FROM Movies WHERE movieID = %s"

        try:
            self.cursor.execute(query, (movieID,))
            return self.cursor.fetchone()
        except mysql.connector.Error as e:
            print("Error retrieving movie:", e)
            return None

    def get_movie_info(self, movieID):
        """ Get infomration about a movie using ID (movies may have the same name)"""
        cursor = self.cursor

        sql = """
            SELECT
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate,
                COUNT(Reviews.reviewID) AS totalReviews,
                ROUND(AVG(Reviews.rating), 1) AS averageRating
            FROM Movies
            LEFT JOIN Reviews ON Movies.movieID = Reviews.movieID
            WHERE Movies.movieID = %s
            GROUP BY
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate
        """

        try:
            cursor.execute(sql, (movieID,))
            results = cursor.fetchone()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving movie information:", e)
            return None

    # Reviews
    def get_all_reviews(self):
        """ Get all reviews from the Reviews table """
        cursor = self.cursor

        sql = """
            SELECT
                Reviews.reviewID,
                Users.userName,
                Movies.movieName,
                Reviews.spoilerAlert,
                Reviews.reviewContent,
                Reviews.rating,
                Reviews.dateCreated
            FROM Reviews
            INNER JOIN Users ON Reviews.userID = Users.userID
            INNER JOIN Movies ON Reviews.movieID = Movies.movieID
            ORDER BY Reviews.dateCreated DESC
        """

        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving all reviews:", e)
            return None

    def get_movie_reviews(self, movieID):
        """ Gets all reviews for a movie by ID """
        cursor = self.cursor

        sql = """
            SELECT
                Users.userName,
                Reviews.spoilerAlert,
                Reviews.reviewContent,
                Reviews.rating,
                Reviews.dateCreated
            FROM Reviews
            INNER JOIN Users ON Reviews.userID = Users.userID
            WHERE Reviews.movieID = %s
            ORDER BY Reviews.dateCreated DESC
        """

        try:
            cursor.execute(sql, (movieID,))
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving the movie's reviews:", e)
            return None

    def get_user_reviews(self, userName):
        """ Get all the reviews made by a user """
        cursor = self.cursor

        sql = """
            SELECT
                Movies.movieName,
                Reviews.spoilerAlert,
                Reviews.reviewContent,
                Reviews.rating,
                Reviews.dateCreated
            FROM Reviews
            INNER JOIN Users ON Reviews.userID = Users.userID
            INNER JOIN Movies ON Reviews.movieID = Movies.movieID
            WHERE Users.userName = %s
            ORDER BY Reviews.dateCreated DESC
        """

        try:
            cursor.execute(sql, (userName,))
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving the user's reviews:", e)
            return None

    # Genres
    def get_all_genres(self):
        """ Get all genres from the Genres table """
        cursor = self.cursor

        sql = """
            SELECT
                Genres.genreID,
                Genres.genreName,
                COUNT(MovieGenres.movieID) AS totalMovies
            FROM Genres
            LEFT JOIN MovieGenres ON Genres.genreID = MovieGenres.genreID
            GROUP BY
                Genres.genreID,
                Genres.genreName
            ORDER BY Genres.genreName
        """

        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving all genres:", e)
            return None

    def get_genre_by_id(self, genreID):
        """ Gets a genre element by ID """
        query = "SELECT * FROM Genres WHERE genreID = %s"

        try:
            self.cursor.execute(query, (genreID,))
            return self.cursor.fetchone()
        except mysql.connector.Error as e:
            print("Error retrieving genre:", e)
            return None

    # MovieGenres
    def get_all_movieGenres(self):
        """ Get all movie genres from the MovieGenres intersection table """
        cursor = self.cursor

        sql = """
            SELECT
                MovieGenres.movieGenresID,
                Movies.movieName,
                Genres.genreName
            FROM MovieGenres
            INNER JOIN Movies ON MovieGenres.movieID = Movies.movieID
            INNER JOIN Genres ON MovieGenres.genreID = Genres.genreID
            ORDER BY MovieGenres.movieGenresID
        """

        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving movieGenres:", e)
            return None

    def get_movie_genre_id(self, movieID, genreID):
        """ Gets a movieGenre by using movieID and genreID """
        query = """
            SELECT movieGenresID
            FROM MovieGenres
            WHERE movieID = %s AND genreID = %s
        """

        try:
            self.cursor.execute(query, (movieID, genreID))
            result = self.cursor.fetchone()
            return result[0] if result else None

        except mysql.connector.Error as e:
            print("Error retrieving movie genre ID:", e)
            return None

    def get_movies_by_genre(self, genreID):
        """ Gets all movies of a genre """
        cursor = self.cursor

        sql = """
            SELECT
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate,
                COUNT(Reviews.reviewID) AS totalReviews,
                ROUND(AVG(Reviews.rating), 1) AS averageRating
            FROM MovieGenres
            INNER JOIN Movies ON MovieGenres.movieID = Movies.movieID
            LEFT JOIN Reviews ON Movies.movieID = Reviews.movieID
            WHERE MovieGenres.genreID = %s
            GROUP BY
                Movies.movieID,
                Movies.movieName,
                Movies.releaseDate
            ORDER BY Movies.movieName
        """

        try:
            cursor.execute(sql, (genreID,))
            results = cursor.fetchall()
            return results

        except mysql.connector.Error as e:
            print("Error retrieving movies by genre:", e)
            return None

    # ---------------------------------------
    # Citation for the following function:
    # Date: 11/23/2026
    # Copied from:
    # Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
    # https://claude.ai
    # Prompt: "Convert the add_movie_genre function to use PL/SQL. "

    # ---------------------------------------
    # Create: INSERT query
    # ---------------------------------------

    def add_movie_genre(self, movieID, genreID):
        """ Adds an element to the MovieGenres intersection table
        Returns the new movieGenresID, or -1 on error. """
        try:
            # Third value is the OUT parameter; callproc returns it filled in
            args = self.cursor.callproc('sp_insert_movieGenre', (movieID, genreID, 0))
            self._commit()
            return args[2]

        except mysql.connector.Error as e:
            print("Error adding movieGenre:", e)
            self._rollback()
            return -1

    # ---------------------------------------
    # Update: UPDATE query
    # ---------------------------------------

    # ---------------------------------------
    # Citation for the following function:
    # Date: 11/23/2026
    # Copied from:
    # Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
    # https://claude.ai
    # Prompt: "Convert the Update function to use PL/SQL. "
    # ---------------------------------------

    def update_movie_genre(self, movieGenresID, movieID, genreID):
        """ Updates an existing element in the MovieGenres table using PL/SQL
            Returns 1 on success, or -1 on error. """
        try:
            self.cursor.callproc('sp_update_movieGenre',
                                 (movieGenresID, movieID, genreID))
            self._commit()
            return 1

        except mysql.connector.Error as e:
            print("Error updating movieGenre:", e)
            self._rollback()
            return -1

    # ---------------------------------------
    # Delete: DELETE query
    # ---------------------------------------

    # ---------------------------------------
    # Citation for the following function:
    # Date: 11/23/2026
    # Copied from:
    # Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model].
    # https://claude.ai
    # Prompt: "Convert the Delete function to use PL/SQL. "
    # ---------------------------------------

    def delete_movie_genre(self, movieGenresID):
        """ Deletes an existing element in the MovieGenres table using PL/SQL
            Returns 1 on success, or -1 on error. """
        try:
            self.cursor.callproc('sp_delete_movieGenre', (movieGenresID,))
            self._commit()
            return 1

        except mysql.connector.Error as e:
            print("Error deleting movieGenre:", e)
            self._rollback()
            return -1
