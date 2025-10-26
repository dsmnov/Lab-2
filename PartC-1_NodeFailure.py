# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster, DefaultEndPoint
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel

# Connect to cluster with with one node being down
cluster = Cluster(['127.0.0.1'], port=9042).connect()

# Prepare statement
write_statement = SimpleStatement('''
              INSERT INTO lab2.users (
                user_id, username, email
              ) VALUES (
                1000, 'StrongConsistency2', 'test@gmail.com'
              );''', consistency_level=ConsistencyLevel.QUORUM)

try:
  # Execute onto node1
  cluster.execute(write_statement)
except Exception as e:
  print('Error:', e)

# Prepare read statement
read_statement = SimpleStatement('SELECT user_id, username, email FROM lab2.users WHERE user_id=1000;',
                                    consistency_level=ConsistencyLevel.QUORUM)

# Immediately attempt to read from node2
result = cluster.execute(read_statement)

# Print results
for row in result:
  print(f'user_id: {row.user_id}. username: {row.username}, email: {row.email}')

cluster.shutdown()