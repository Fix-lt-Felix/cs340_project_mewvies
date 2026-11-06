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
        debugging database joins.
"""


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

        cursor.execute(sql)
        results = cursor.fetchall()

        return results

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

        cursor.execute(sql, (userName,))
        results = cursor.fetchone()

        return results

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

        cursor.execute(sql)
        results = cursor.fetchall()
        return results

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

        cursor.execute(sql, (movieID,))
        results = cursor.fetchone()
        return results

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

        cursor.execute(sql)
        results = cursor.fetchall()
        return results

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

        cursor.execute(sql, (movieID,))
        results = cursor.fetchall()
        return results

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

        cursor.execute(sql, (userName,))
        results = cursor.fetchall()

        return results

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

        cursor.execute(sql)
        results = cursor.fetchall()
        return results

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

        cursor.execute(sql)
        results = cursor.fetchall()
        return results

    def get_movies_of_genre(self, genreID):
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

        cursor.execute(sql, (genreID,))
        results = cursor.fetchall()
        return results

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
        cursor.execute(sql, (movieID, genreID))
        self._commit()
        result = cursor.rowcount
        return result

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

        cursor.execute(sql, (movieID, genreID, movieGenresID))
        self._commit()
        rowcount = cursor.rowcount
        return rowcount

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

        cursor.execute(sql, (movieGenresID,))
        self._commit()
        rowcount = cursor.rowcount

        return rowcount
