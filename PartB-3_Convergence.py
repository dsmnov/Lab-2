# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel

# Connect to cluster (node1) while node 3 is down
cluster = Cluster(['127.0.0.1'], port=9042).connect()

# Prepare statement
statement = SimpleStatement('INSERT INTO lab2.users (user_id, username, email) VALUES (%s, %s, %s);',
                             consistency_level=ConsistencyLevel.QUORUM)

try:
  # Write from node1 and check it in node 3 when restarted
  cluster.execute(statement, (456, 'convergence_test', 'test@gmail.com'))
  print('Write Success')

except Exception as e:
  print('Error:', e)

cluster.shutdown()