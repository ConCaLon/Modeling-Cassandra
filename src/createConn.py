import csv
from cassandra.cluster import Cluster
# import các file từ cql_queries.py
from cql_queries import create_table_queries, drop_table_queries

"""Kết nối tới cassandra và tạo keyspace sparkify"""
cluster = Cluster(['127.0.0.1'], port=9042)
session = cluster.connect()
    
session.execute("""
    CREATE KEYSPACE IF NOT EXISTS sparkify
    WITH REPLICATION = {'class': 'SimpleStrategy', 'replication_factor': 1}""")
session.set_keyspace('sparkify')

file = 'event_datafile_new.csv'

with  open(file, encoding='utf8') as f:
    csvreader = csv.reader(f)
    next(csvreader)
    for line in csvreader:
        query = "INSERT INTO session_item (artist, song, length, sessionId, itemInSession)"
        query = query + "VALUES (%s, %s, %s, %s, %s)"
        session.execute(query, (line[0], line[10], float(line[5]), int(line[8]), int(line[3])) )
                       
select_query1 = "SELECT artist, song, length FROM session_item WHERE sessionId = 338 AND itemInSession = 4"
try:
    rows = session.execute(select_query1)
except Exception as e:
    print(e)
    
for row in rows:
    print(row)