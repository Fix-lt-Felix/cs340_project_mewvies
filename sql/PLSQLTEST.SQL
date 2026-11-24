/* ***********************************************************
*    Group 79 - Mewvies                                      *
*    CS340 Project Step 3, Fall 2026                         *
*    Felix Chavez and Edgar Montalvo Macuixtle               *
*    Date: 11-23-2026                                        *
*                                                            *
*    PLSQL.sql:                                              *
*    The following is a list of queries used by the          *
*    application-tier interface (mewvies.py).                *
*                                                            *
*    Citation:                                               *
*    Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  * 
*    [Large language model]. https://claude.ai               *
*    Claude was used to program a test program for the       *
*    PLSQL.sql file                                          *                         
************************************************************ */
-- Setup: a movie, a genre, a link, and a child table that references the link
INSERT INTO Movies (movieName, releaseDate) VALUES ('Test Movie', '2001-05-18');
SET @m = LAST_INSERT_ID();
INSERT INTO Genres (genreName) VALUES ('Test Genre');
SET @g = LAST_INSERT_ID();
INSERT INTO MovieGenres (movieID, genreID) VALUES (@m, @g);
SET @mg = LAST_INSERT_ID();

DROP TABLE IF EXISTS TestMovieGenreRef;
CREATE TABLE TestMovieGenreRef (
    refID         INT AUTO_INCREMENT PRIMARY KEY,
    movieGenresID INT NOT NULL,
    FOREIGN KEY (movieGenresID) REFERENCES MovieGenres (movieGenresID)
) ENGINE=InnoDB;
INSERT INTO TestMovieGenreRef (movieGenresID) VALUES (@mg);

-- Test wrapper: calls the delete and captures the error instead of stopping the script
DROP PROCEDURE IF EXISTS sp_test_resignal;
DELIMITER //
CREATE PROCEDURE sp_test_resignal ()
BEGIN
    DECLARE v_errno INT DEFAULT 0;
    DECLARE v_rowStillExists INT DEFAULT 0;

    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1 v_errno = MYSQL_ERRNO;
    END;

    CALL sp_delete_movieGenre(@mg);   -- should fail: the row is still referenced

    SELECT COUNT(*) INTO v_rowStillExists
    FROM   MovieGenres
    WHERE  movieGenresID = @mg;

    SELECT v_errno          AS errorNumber,      -- expect 1451
           v_rowStillExists AS rowStillExists,   -- expect 1
           CASE WHEN v_errno = 1451 AND v_rowStillExists = 1
                THEN 'PASS' ELSE 'FAIL' END AS testResult;
END //
DELIMITER ;

CALL sp_test_resignal();

-- Cleanup
DROP PROCEDURE IF EXISTS sp_test_resignal;
DROP TABLE IF EXISTS TestMovieGenreRef;
DELETE FROM MovieGenres WHERE movieGenresID = @mg;
DELETE FROM Movies WHERE movieID = @m;
DELETE FROM Genres WHERE genreID = @g;
