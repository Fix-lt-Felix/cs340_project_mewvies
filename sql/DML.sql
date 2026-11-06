/* ***********************************************************
*    Group 79 - Mewvies                                      *
*    CS340 Project Step 3, Fall 2026                         *
*    Felix Chavez and Edgar Montalvo Macuixtle               *
*    Date: 11-05-2026                                        *
*                                                            *
*    DML.sql:                                                    *
*    The following is a list of queries used by the          *
*    application-tier interface (mewvies.py).                *
*                                                            *
*    Citation:                                               *
*    Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  * 
*    [Large language model]. https://claude.ai               *
*    Used for reviewing SQL query syntax to get the average  *
*    rating of a movie and for debugging database joins.     *
************************************************************ */

-- -------------------------------
--           Users              --
-- -------------------------------

-- READ all user IDs, first/last names, email, date of account and get 
-- the total number of reviews made. Sorts by userID.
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

-- READ a user's user ID, username, email, date of account, and total number of reviews.
-- requires a username be provided. (user profile)
SELECT
    Users.userID,
    Users.userName,
    Users.email,
    Users.dateCreated,
    COUNT(Reviews.reviewID) AS totalReviews
FROM Users
LEFT JOIN Reviews ON Users.userID = Reviews.userID
WHERE Users.userName = @userName
GROUP BY
    Users.userID,
    Users.userName,
    Users.email,
    Users.dateCreated


-- -------------------------------
--           Movies             --
-- -------------------------------

-- READ all movie IDs, names, release dates, total number of reviews, and average rating.
-- sorts by movie name.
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

-- READ a movie's ID, name, release date, total number of reviews, and calculate average rating.
-- requires a movieID be provided. (movie info)
SELECT
    Movies.movieID,
    Movies.movieName,
    Movies.releaseDate,
    COUNT(Reviews.reviewID) AS totalReviews,
    ROUND(AVG(Reviews.rating), 1) AS averageRating
FROM Movies
LEFT JOIN Reviews ON Movies.movieID = Reviews.movieID
WHERE Movies.movieID = @movieID
GROUP BY
    Movies.movieID,
    Movies.movieName,
    Movies.releaseDate


-- -------------------------------
--           Reviews            --
-- -------------------------------

-- READ all review's ID, username of reviewer, movie's name, spoiler alert tag, review content,
-- rating, and date of posting. sorts by date created in descending order.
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

-- READ all reviews of a movie getting username of reviewer, spoiler alert tag, review content,
-- rating, and date of posting. Requires a movieID be provided. Sorts by date created in descending 
-- order. (Movie's Reviews)
SELECT
    Users.userName,
    Reviews.spoilerAlert,
    Reviews.reviewContent,
    Reviews.rating,
    Reviews.dateCreated
FROM Reviews
INNER JOIN Users ON Reviews.userID = Users.userID
WHERE Reviews.movieID = @movieID
ORDER BY Reviews.dateCreated DESC

-- READ all reviews made by a user getting movie names, spoiler alert tags, review contents, ratings, and
-- date of posting. Requires a userName be provided. Sorts by date created in descending order. (User's Reviews)
SELECT
    Movies.movieName,
    Reviews.spoilerAlert,
    Reviews.reviewContent,
    Reviews.rating,
    Reviews.dateCreated
FROM Reviews
INNER JOIN Users ON Reviews.userID = Users.userID
INNER JOIN Movies ON Reviews.movieID = Movies.movieID
WHERE Users.userName = @userName
ORDER BY Reviews.dateCreated DESC


-- -------------------------------
--           Genres             --
-- -------------------------------

-- READ all genre's IDs, names, and total number of movies in category
-- sorts by genre's name.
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



-- -------------------------------
--           MovieGenres        --
-- -------------------------------

-- READ all movie genres' IDs, movie names, and genre names. sorts by movieGenreID
SELECT
    MovieGenres.movieGenresID,
    Movies.movieName,
    Genres.genreName
FROM MovieGenres
INNER JOIN Movies ON MovieGenres.movieID = Movies.movieID
INNER JOIN Genres ON MovieGenres.genreID = Genres.genreID
ORDER BY MovieGenres.movieGenresID

-- READ all movies of a genre category getting movies' IDs, names, release dates, 
-- total number of reviews, and calculate the average ratings. requires a genreID 
-- be provided. sorts by movie's name. (Genre's movie catalog)
SELECT
    Movies.movieID,
    Movies.movieName,
    Movies.releaseDate,
    COUNT(Reviews.reviewID) AS totalReviews,
    ROUND(AVG(Reviews.rating), 1) AS averageRating
FROM MovieGenres
INNER JOIN Movies ON MovieGenres.movieID = Movies.movieID
LEFT JOIN Reviews ON Movies.movieID = Reviews.movieID
WHERE MovieGenres.genreID = @genreID
GROUP BY
    Movies.movieID,
    Movies.movieName,
    Movies.releaseDate
ORDER BY Movies.movieName

-- CREATE a movieGenres element. Requires a movieID and genreID.
INSERT INTO MovieGenres (movieID, genreID)
        VALUES (@movieID, @genreID)

-- UPDATE a movieGenres element. Requires a movieGenresID, movieID, and genreID.
UPDATE MovieGenres
SET movieID = @movieID, genreID = @genreID
WHERE movieGenresID = @movieGenresID

-- DELETE a movieGenres element. Requires a movieGenresID.
DELETE FROM MovieGenres
WHERE movieGenresID = @MovieGenresID