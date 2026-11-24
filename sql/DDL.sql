/* ***********************************************************
*    Group 79 - Mewvies                                      *
*    CS340 Project Step 2, Fall 2026                         *
*    Felix Chavez and Edgar Montalvo Macuixtle               *
*    Date: 10-23-2026                                        *
*                                                            *
*    DDL.sql:                                                *
*    The following queries will create the 5 tables,         *
*    checking for existence and droping those that do exist. *
*    Then 3 sample rows will be inserted to each table.      *
*                                                            *
*    Citation:                                               *
*    Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  * 
*    [Large language model]. https://claude.ai               *
*    Claude was used write the prodecure to reset            *
*    (drop, recreate, and reload) the database.              *
************************************************************ */

-- -------------------------------
-- Disable Foreign Key checks  --
-- -------------------------------
SET FOREIGN_KEY_CHECKS = 0;
SET AUTOCOMMIT = 0;


-- -------------------------------------------
-- Create Schema if it does not yet exist  --
-- -------------------------------------------
CREATE SCHEMA IF NOT EXISTS mewvies_database DEFAULT CHARACTER SET utf8 ;
USE mewvies_database;

-- -------------------------------------------             --
-- Reset Procedure                                         --
--                                                         --
-- Citation:                                               --        
-- Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  --
-- [Large language model]. https://claude.ai               --
-- Date: 11/23/2026                                        --
-- Prompt: Create a procudure that reset the database      --
-- and reloads the sample data                             --
-- -------------------------------------------             --

DROP PROCEDURE IF EXISTS sp_reset_database;
DELIMITER //
CREATE PROCEDURE sp_reset_database ()
COMMENT 'Drop, recreate and reload every table with sample data.'
BEGIN
    SET FOREIGN_KEY_CHECKS = 0;
    DROP TABLE IF EXISTS MovieGenres;
    DROP TABLE IF EXISTS Reviews;
    DROP TABLE IF EXISTS Genres;
    DROP TABLE IF EXISTS Movies;
    DROP TABLE IF EXISTS Users;
    SET FOREIGN_KEY_CHECKS = 1;

    -- -------------------------------------
    -- Table Structures for Users Table  --
    -- -------------------------------------

    -- Create Users Table
    DROP TABLE IF EXISTS Users;
    CREATE TABLE Users (
        userID INT NOT NULL AUTO_INCREMENT,
        email VARCHAR(124) UNIQUE NOT NULL,
        userName VARCHAR(50) UNIQUE NOT NULL,
        firstName VARCHAR(255) NOT NULL,
        lastName VARCHAR(255) NOT NULL,
        dateCreated DATE NOT NULL DEFAULT (CURRENT_DATE),
        PRIMARY KEY (userID)
    );

    -- Populate Users table with sample data
    INSERT INTO Users (`email`,`userName`,`firstName`,`lastName`)
        VALUES  ('useremail1@example.com', 'PabloHoney', 'Thom', 'Yorke'),
                ('ohtani@example.com', 'shotime', 'Shohei', 'Ohtani'),
                ('Grohl@example.com', 	'Everlong', 'Dave', 'Grohl' );


    -- --------------------------------------
    -- Table Structures for Movies Table  --
    -- --------------------------------------

    -- Create Movies Table
    DROP TABLE IF EXISTS Movies;
    CREATE TABLE Movies (
        movieID INT NOT NULL AUTO_INCREMENT,
        movieName VARCHAR(255) NOT NULL,
        releaseDate DATE NOT NULL,
        PRIMARY KEY (movieID),
        UNIQUE INDEX uq_movieName_releaseDate (movieName, releaseDate)
    );

    -- Populate Movies table with sample data
    INSERT INTO Movies(`movieName`, `releaseDate`) 
        VALUES  ('Fight Club', '1999-10-15' ),
                ('Kung Fu Hustle', '2005-01-25'),
                ('Rush Hour', '1998-09-18');


    -- ---------------------------------------
    -- Table Structures for Reviews Table  --
    -- ---------------------------------------

    -- Create Reviews Table
    DROP TABLE IF EXISTS Reviews;
    CREATE TABLE Reviews(
        reviewID INT NOT NULL AUTO_INCREMENT,
        userID INT,
        movieID INT NOT NULL,
        rating DECIMAL(3,1) NOT NULL,
        spoilerAlert TINYINT(1) NOT NULL DEFAULT 0,
        reviewContent VARCHAR(1025) NULL,
        dateCreated DATE NOT NULL DEFAULT (CURRENT_DATE),
        dateUpdated DATE NULL,
        PRIMARY KEY (reviewID),
        FOREIGN KEY (userID) REFERENCES Users(userID) ON DELETE CASCADE,
        FOREIGN KEY (movieID) REFERENCES Movies(movieID) ON DELETE CASCADE,
        UNIQUE INDEX uq_user_movie (userID, movieID),
        CONSTRAINT check_rating CHECK (rating BETWEEN 1.0 AND 10.0)
    );

    -- Populate Reviews table with sample data
    INSERT INTO Reviews (`userID`, `movieID`, `rating`, `spoilerAlert`, `reviewContent`)
        VALUES  ((SELECT userID from Users WHERE userName = 'Everlong'),
                (SELECT movieID from Movies WHERE movieName = 'Rush Hour' AND releaseDate = '1998-09-18'),
                8.4, 0, 'Overall one of the funniest movies I have seen. Chris Tucker and Jackie Chan are a dynamic duo.'),

                ((SELECT userID from Users WHERE userName = 'shotime'),
                (SELECT movieID from Movies WHERE movieName = 'Fight Club' AND releaseDate = '1999-10-15'),
                8.7, 1, 'The plot twist where tyler Durden was the alter ego of The Narrator! I never expected it!'),

                ((SELECT userID from Users WHERE userName = 'PabloHoney'), 
                (SELECT movieID from Movies WHERE movieName = 'Kung Fu Hustle' AND releaseDate = '2005-01-25'),
                7, 0, 'This movie is a parody of Chinese martial arts with a funny story.');


    -- --------------------------------------
    -- Table Structures for Genres Table  --
    -- --------------------------------------

    -- Create Genres Table
    DROP TABLE IF EXISTS Genres;
    CREATE TABLE Genres (
        genreID INT NOT NULL AUTO_INCREMENT,
        genreName VARCHAR(50) UNIQUE NOT NULL,
        PRIMARY KEY (genreID)
    );

    -- Populate Genres table with sample data
    INSERT INTO Genres(`genreName`) 
        VALUES  ('Comedy'),
                ('Action'),
                ('Drama');


    -- -------------------------------------------
    -- Table Structures for MovieGenres Table  --
    -- -------------------------------------------

    -- Create MovieGenres Intersection Table
    DROP TABLE IF EXISTS MovieGenres;
    CREATE TABLE MovieGenres (
        movieGenresID INT NOT NULL AUTO_INCREMENT,
        movieID INT NOT NULL,
        genreID INT NOT NULL,
        PRIMARY KEY (movieGenresID),
        FOREIGN KEY (movieID) REFERENCES Movies(movieID) ON DELETE CASCADE,
        FOREIGN KEY (genreID) REFERENCES Genres(genreID) ON DELETE CASCADE,
        UNIQUE INDEX uq_movie_genre (movieID, genreID)
    );

    -- Populate MovieGenres table with sample data
    INSERT INTO MovieGenres(`movieID`, `genreID`) 
        VALUES  (( SELECT movieId FROM Movies WHERE movieName = 'Fight Club' and releaseDate='1999-10-15'),
                ( SELECT genreId FROM Genres WHERE genreName = 'Drama')),

                ((SELECT movieId FROM Movies WHERE movieName = 'Kung Fu Hustle' and releaseDate='2005-01-25'),
                ( SELECT genreId FROM Genres WHERE  genreName = 'Comedy')),

                ((SELECT movieId FROM Movies WHERE movieName = 'Rush Hour' and releaseDate='1998-09-18'), 
                ( SELECT genreId FROM Genres WHERE  genreName = 'Action'));

END //
DELIMITER ;
-- ------------------------------
-- Enable Foreign Key checks  --
-- ------------------------------
SET FOREIGN_KEY_CHECKS = 1;
COMMIT;
