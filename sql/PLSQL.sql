/* ***********************************************************
*    Group 79 - Mewvies                                      *
*    CS340 Project Step 3, Fall 2026                         *
*    Felix Chavez and Edgar Montalvo Macuixtle               *
*    Date: 11-23-2026                                        *
*                                                            *
*    PLSQL.sql:                                                *
*    The following is a list of queries used by the          *
*    application-tier interface (mewvies.py).                *
*                                                            *
*    Citation:                                               *
*    Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  * 
*    [Large language model]. https://claude.ai               *
*    Claude was used to convert the orginal SQL INSERT,      *
*    UPDATE, and DELETE statements for the movieGenres table *
*    into MYQSL stored procedures.                           *
*                                                            *
************************************************************ */

-- -------------------------------
-- Insert Stored Procedure                                 --
--                                                         --
-- Citation:                                               --        
-- Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  --
-- [Large language model]. https://claude.ai               --
-- Date: 11/23/2026                                        --
-- Prompt: Convert this sql INSERT into a stored           --
-- procedure                                               --
-- -------------------------------------------             --
DROP PROCEDURE IF EXISTS sp_insert_movieGenre;
DELIMITER //
CREATE PROCEDURE sp_insert_movieGenre (
    IN p_movieID INT,
    IN p_genreID INT,
    OUT p_newMovieGenresID INT
)
COMMENT 'Create a MovieGenres element. Requires a movieID and genreID.'
BEGIN
    INSERT INTO `MovieGenres` (movieID, genreID)
    VALUES (p_movieID, p_genreID);

    SET p_newMovieGenresID = LAST_INSERT_ID();
END //
DELIMITER ;

DROP PROCEDURE IF EXISTS sp_update_movieGenre;
DELIMITER //

-- -------------------------------
-- Update Stored Procedure                                 --
--                                                         --
-- Citation:                                               --        
-- Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  --
-- [Large language model]. https://claude.ai               --
-- Date: 11/23/2026                                        --
-- Prompt: Convert this sql UPDATE into a stored           --
-- procedure                                               --
-- -------------------------------------------             --
CREATE PROCEDURE sp_update_movieGenre (
    IN p_movieGenresID INT, 
    IN p_movieID INT, 
    IN p_genreID INT
)
    COMMENT 'UPDATE a movieGenres element. Requires a movieGenresID, movieID, and genreID.'
    BEGIN
        -- UPDATE a movieGenres element. Requires a movieGenresID, movieID, and genreID.
        UPDATE `MovieGenres`
        SET movieID = p_movieID, 
            genreID = p_genreID
        WHERE movieGenresID = p_movieGenresID;
    END //
DELIMITER ;

-- -------------------------------
-- Delete Stored Procedure                                 --
--                                                         --
-- Citation:                                               --        
-- Anthropic. (November 2026). Claude (Claude Sonnet 5.5)  --
-- [Large language model]. https://claude.ai               --
-- Date: 11/23/2026                                        --
-- Prompt: Convert this sql DELETE into a stored           --
-- procedure                                               --
-- -------------------------------------------             --
DROP PROCEDURE IF EXISTS sp_delete_movieGenre;
DELIMITER //
CREATE PROCEDURE sp_delete_movieGenre(
    IN p_movieGenresID INT
)
    COMMENT 'DELETE a movieGenres element. Requires a movieGenresID.'
    BEGIN
        -- DELETE a movieGenres element. Requires a movieGenresID.
        DECLARE EXIT HANDLER FOR SQLEXCEPTION   
        BEGIN
            ROLLBACK;
            RESIGNAL;
        END;

    START TRANSACTION;
    DELETE FROM `MovieGenres` WHERE movieGenresID = p_movieGenresID;
    COMMIT;

    END //
DELIMITER ;
