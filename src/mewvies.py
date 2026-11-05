import mysql.connector


class Mewvies_queries(object):
    """Python app that queries relationships in mewvies_db"""

    def __init__(self, cursor, connection=None):
        self.cursor = cursor
        self.connection = connection


    def _commit(self):
        """Commit if a connection object was provided."""
        if self.connection is not None:
            self.connection.commit()

    def get_all_users(self):
        pass

    def get_all_movies(self):
            pass

    def get_all_reviews(self):
            pass

    def get_all_genres(self):
            pass

    def get_all_movieGenres(self):
            pass

    def add_movie_genre(self):
          pass

    def update_movie_genre(self):
          pass

    def delete_movie_genre(self):
          pass
