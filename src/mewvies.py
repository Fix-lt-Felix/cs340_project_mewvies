"""
    Group 79 - Mewvies
    CS340 Project Step 3, Fall 2026
    Felix Chavez and Edgar Montalvo Macuixtle
    Date: 11-05-2026

    mewvies.py:
    This file is the Python Application-Tier code that defines
    the class implementing the application-tier interface.

    Citation:
        Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
        Used for reviewing SQL query syntax to get the average rating of a movie and for
        debugging database joins. Finally, I also asked for help creating my try-except blocks,
        for which is recommended using _rollback for the CUD operations as well.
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
    # Create: INSERT query
    # ---------------------------------------
    def add_movie_genre(self, movieID, genreID):
        """ Adds an element to the MovieGenres inersection table """
        cursor = self.cursor

        sql = """
        INSERT INTO MovieGenres (movieID, genreID)
        VALUES (%s, %s)
        """
        try:
            cursor.execute(sql, (movieID, genreID))
            self._commit()

            result = cursor.rowcount
            return result

        except mysql.connector.Error as e:
            print("Error adding movieGenre:", e)
            self._rollback()
            return -1

    # ---------------------------------------
    # Update: UPDATE query
    # ---------------------------------------

    def update_movie_genre(self, movieGenresID, movieID, genreID):
        """ Updates an existing element in the MovieGenres table """
        cursor = self.cursor

        sql = """
        UPDATE MovieGenres
        SET movieID = %s, genreID = %s
        WHERE movieGenresID = %s
        """

        try:
            cursor.execute(sql, (movieID, genreID, movieGenresID))
            self._commit()

            rowcount = cursor.rowcount
            return rowcount

        except mysql.connector.Error as e:
            print("Error updating movieGenre:", e)
            self._rollback()
            return -1

    # ---------------------------------------
    # Delete: DELETE query
    # ---------------------------------------
    def delete_movie_genre(self, movieGenresID):
        """ Deletes an existing element in the MovieGenres table """
        cursor = self.cursor

        sql = """
        DELETE FROM MovieGenres
        WHERE movieGenresID = %s
        """

        try:
            cursor.execute(sql, (movieGenresID,))
            self._commit()

            rowcount = cursor.rowcount
            return rowcount

        except mysql.connector.Error as e:
            print("Error deleting movieGenre:", e)
            self._rollback()
            return -1
