# Mewvies

*CS-340 - Introduction to Databases | Project Step 3*  
*Group 79*  
*Authors: Edgar Montalvo Macuixtle, Felix Chavez* 

Project Description:
--------------------------------------------------
Mewvies is a database driven website where users can rate and review movies.

The database contains five tables: Users, Reviews, Movies, MovieGenres, and Genres. The MovieGenres intersection table connects Movies to Genres.

The Python Application-tier code manages database connections, contains methods that execute SQL queries, and provides controlled access to the data. For example the method, get_user_profile, reads a users profile by their userName.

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
- MySQL or a compatible MariaDB server
- mysql-connector-python library

This program was developed on Visual Studio Code and used MySQL as a Database. 


Database Setup
--------------------------------------------------
You might need two terminals but one works fine for this part. A second terminal is highly recommended one to host your database initialization commands, and a second to run the standalone Python interface application.

#### 1. Login into MySQL server
Run the following command to set up the database and load the project schema.
 ``` 
 mysql -u <user> -p -e "CREATE DATABASE mewvies;" 
 ```

```
mysql -u <user> -p mewvies < sql/DDL.sql
```

#### 2. Install Dependency
If you have not installed MySQL connector dependency that allows you to connect to the database, run the following command in the terminal:  

```
python -m pip install mysql-connector-python.
```

This program was developed and tested using MySQL 8.0 Command Line Client (CLI).


Running the Application
--------------------------------------------------
After setting up the database and installing the required Python library:
1. On a second terminal, navigate to the root directory (CS340-project/)
2. Make sure either MySQL or MariaDB server is running.
3. Run the following command: 
```bash
python src/cli.py
```

Expected Output
--------------------------------------------------
The expected output will be all information on the tables for User, Movie, Review, Genre, MovieGenre. Records or rows will also be returned. 

| Test | Operation | Expected Result |
| --- | --- | --- |
| 1 | Read all users | All user records are returned |
| 2 | Read user profile | User profile record is returned (username, email, totalReviews, account created) |
| 3 | Read all movies | All movies are returned |
| 4 | Read movie info | include total reviews...maybe average review score? |
| 5 | Read all reviews | All reviews posted by users are returned |
| 6 | Read a Users reviews | Returns all reviews posted by that individual user. |
| 7 | Read a Movies reviews | Returns all reviews for that movie |
| 8 | Read all genres | Returns all genres |
| 9 | Read all movies for a genre | Returns movies that fall into a specific genre |

 Acknowledgements and Citations
 --------------------------------------------------
### cli.py
It establishes a connection with the database, imports the application-tier class,
and calls every method in the application-tier. The output is then displayed to demonstrate
successful execution.

Citation:
    Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
    Used for creating a function that neatly displays into a table the resulting data from the
    application-tier interface.
### mewvies.py

This file is the Python Application-Tier code that defines
the class implementing the application-tier interface.

Citation:
    Anthropic. (November 2026). Claude (Claude Sonnet 5.5) [Large language model]. https://claude.ai
    Used for reviewing SQL query syntax to get the average rating of a movie and for
    debugging database joins.
"""
  
### db_connector.py
Citation: Code was adapted from Week 5: Advanced SQL Assignment. Error
          handling was added for connectiong to database.


Curry, M. (November 2026). CS340 Fall 2026
Canvas: Advanced SQL Assignment (on Gradescope) [Course material]

### README.MD
Google. (November 2026). Gemini [Large language model]. google.com
Used for optimizing script pathing logic, verifying comment blocks within structural SQL configurations, and formatting comprehensive markdown project documentation layout trees.