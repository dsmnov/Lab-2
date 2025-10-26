# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel
import time

node_2 = Cluster(['127.0.0.1'], port=9142).connect()

# Prepare read statement
read_statement = SimpleStatement('SELECT user_id, username, email FROM lab2.users WHERE user_id=1;',
                                    consistency_level=ConsistencyLevel.ONE)


# Immediately attempt to read from node2 and loop until change is visible
username = None
while username != 'eventualconsistency':
  result = node_2.execute(read_statement)

  # Print results
  for row in result:
    username = row.username
    print(f'user_id: {row.user_id}. username: {row.username}, email: {row.email}')

node_2.shutdown()