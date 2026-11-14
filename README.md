# Mewvies

*CS-340 - Introduction to Databases | Project Step 3*  
*Group 79*  
*Authors: Edgar Montalvo Macuixtle, Felix Chavez* 

Project Description:
--------------------------------------------------
Mewvies is a database-driven website where users can rate and review movies.

The database contains five tables: Users, Reviews, Movies, MovieGenres, and Genres. The MovieGenres intersection table connects Movies to Genres.

The Python application tier code manages database connections, contains methods that execute SQL queries, and provides controlled access to the data. For example, the method *get_user_profile* reads a user's profile by their userName.

Project Structure
--------------------------------------------------
#### CS340-project/ 

* **docs/**  
  * `ERD.png`
  * `schema_diagram.png`
* **sql/**
  * `DDL.sql`
  * `DML.sql`
* **src/**
  * `db_connector.py`
  * `cli.py`
* **CLI_OUT.txt**
* **requirements.txt**
* **README.md**
--------------------------------------------------
### Required Software and Tools
- Python 3
- MySQL or MariaDB server
- mysql-connector-python library

This program was developed in Visual Studio Code and used MySQL as the database. 


## Database Setup
--------------------------------------------------
Two terminals are recommended: one for the database setup commands and one for running the Python application.

#### 1. Start a MySQL or MariaDB server. 

#### 2. In a terminal, go to the project sql folder (CS340-project/sql) and run the command: 
```bash
mysql -u <user> -p
```
#### 3. Load the project DDL file to create the database and the five tables and switch to the database:
  ```sql
  SOURCE sql/DDL.sql;
  ```
#### 4. Confirm that the tables exist:
```sql
SHOW TABLES;
```
#### 5. Confirm that the tables contain data:
  ```sql
  SELECT COUNT(*) FROM Users;
  ```
  To confirm that another table contains data:
  ```
  SELECT COUNT(*) FROM Movies;
  ```
## Running the Application
--------------------------------------------------

After setting up the database:

#### 1. In a second terminal, navigate to the src folder in the project directory (`CS340-project/src`).
#### 2. Open the db_connector.py file.
#### 3. In the create_connection() function, update the host, user, and password with your database credentials.
  ```python
  conn = mysql.connector.connect(
      host='',
      user='',
      password='',
      database='mewvies_database'
  )
  ```
#### 4. Install the dependencies. A requirements file is included for this:
   ```bash
   python -m pip install -r requirements.txt
   ```
   To install the MySQL connector manually, run:
   ```bash
   python -m pip install mysql-connector-python
   ```

#### 5. After the dependencies have been installed, run the application:
   ```bash
   python src/cli.py
   ```
   or
   ```bash
   py src/cli.py
   ```

This program was developed and tested using the MySQL 8.0 Command Line Client (CLI).

Expected Output
--------------------------------------------------
The expected output will be all information on the tables for Users, Movies, Reviews, Genres, and MovieGenres will also be returned. 

| Test | Operation | Expected Result |
| --- | --- | --- |
| 1 | Read_all_users       | userID, userName, firstName, lastName, email, dateCreated, totalReviews        |
| 2 | Read_user_profile    | userID, userName, email, dateCreated, totalReviews                         |
| 3 | Read_user_reviews    | movieName, spoilerAlert, reviewContent, rating, dateCreated|
| 4 | Read_all_movies      | movieID, movieName, releaseDate, totalReviews, averageRating                       |
| 5 | Read_movie_info       | movieID, movieName, releaseDate, totalReviews, averageRating                       |
| 6 | Read_all_reviews      | reviewID, userName, movieName, spoilerAlert, reviewContent, rating, dateCreated  |
| 7 | Read_movie_reviews    | userName, spoilerAlert, reviewContent, rating, dateCreated                |
| 8 | Read_movies_of_genre | movieID, movieName, releaseDate, totalReviews, averageRating                       |
| 9 | Read_all_movieGenres | movieGenresID, movieName, genreName |
10  | add_movie_genre      | movieGenresID, movieName, genreName  |
11  | update_movie_genre    | movieGenresID, movieName, genreName |
12  | delete_movie_genre    | movieGenresID, movieName, genreName |


 Acknowledgements and Citations
 --------------------------------------------------
 AI was used to check Markdown grammar, create an easy to read display table for results in cli.py (results were already being returned just not easy to read format), reviewing syntax for geting a rating score in mewview.py, adapting code from Week 5: Advanced SQL Assignment. 

 All other work is orginal.    
### cli.py
It establishes a connection with the database, imports the application tier class,
and calls every method in the application tier. The output is then displayed to demonstrate
successful execution.

Citation:
    Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
    Used for creating a function that neatly displays the resulting data from the application tier interface in a table.
### mewvies.py

This file is the Python application tier code that defines
the class implementing the application tier interface.

Citation:
    Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
    Used for reviewing SQL query syntax to get the average rating of a movie and for
    debugging database joins.
"""
  
### db_connector.py
Citation: Code was adapted from Week 5: Advanced SQL Assignment. Error handling was added for connecting to the database


Curry, M. (November 2026). CS340 Fall 2026
Canvas: Advanced SQL Assignment (on Gradescope) [Course material]

### README.MD
Google. (November 2026). Gemini [Large language model]. google.com
Used for optimizing script pathing logic, verifying comment blocks within structural SQL configurations, and formatting comprehensive Markdown project documentation layout trees.

### README.MD
Anthropic. (2026, November 12). Claude (Sonnet 5.5) [Large language model]. https://claude.ai

Used to check grammar, reword sentences, and make more detailed database setup steps. 
