# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
import time

# Model Data - user_id, username, email
USERS = [
  (1, 'A', 'A@gmail.com'),
  (2, 'B', 'B@gmail.com'),
  (3, 'C', 'C@gmail.com')
]

# Connect to cluster
cluster = Cluster(['127.0.0.1'], port=9042)
session = cluster.connect()

# Create Keyspace with simple replication on all nodes
session.execute('''
                CREATE KEYSPACE IF NOT EXISTS lab2
                WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 3};
                ''')

# Create Tables
session.execute('''
                CREATE TABLE IF NOT EXISTS lab2.users (
                  user_id int PRIMARY KEY,
                  username text,
                  email text
                );
                ''')

time.sleep(5)

# Insert sample data
for user_id, name, email in USERS:
  session.execute(
                  'INSERT INTO lab2.users (user_id, username, email)' 
                  'VALUES (%s, %s, %s);',
                  (user_id, name, email)
                  )

# Check data has successfully been inserted 
rows = session.execute('Select * FROM lab2.users;')
for row in rows:
  print(row.user_id, row.username, row.email)

cluster.shutdown()