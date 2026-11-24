from db_connector import create_connection, close_connection
from mewvies import Mewvies_queries   # change to your class file's name

connection, cursor = create_connection()

if connection is None:
    print("Could not connect. Check the error above and db_connector.py.")
    raise SystemExit(1)

q = Mewvies_queries(cursor, connection)

print("reset:", q.reset_database())             # True
print("users:", q.get_all_users())              # the 3 sample users
new_id = q.add_movie_genre(1, 1)
print("new movieGenresID:", new_id)             # a number, not -1
print("movieGenres:", q.get_all_movieGenres())

close_connection(connection, cursor)
