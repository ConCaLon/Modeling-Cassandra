session_item_drop = "DROP TABLE IF EXISTS session_item"

# Q1: Lấy chi tiết bài hát (artist, song, length) trong một phiên (sessionId, itemInSession)
session_item_create = """
    CREATE TABLE IF NOT EXISTS session_item(
        sessionId int,
        itemInSession int,
        artist text,
        song NVARCHAR(256),
        length float,
        PRIMARY KEY (sessionId, itemInSession)
        ) """
        
create_table_queries = [session_item_create]
drop_table_queries = [session_item_drop]
