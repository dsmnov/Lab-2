# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel

# Connect to node1 and node 2
node_1 = Cluster(['127.0.0.1'], port=9042).connect()
node_2 = Cluster(['127.0.0.1'], port=9142).connect()

# Prepare statement
write_statement = SimpleStatement('''
              INSERT INTO lab2.users (
                user_id, username, email
              ) VALUES (
                999, 'StrongConsistency', 'test@gmail.com'
              );''', consistency_level=ConsistencyLevel.QUORUM)

# Execute onto node1
node_1.execute(write_statement)

# Prepare read statement
read_statement = SimpleStatement('SELECT user_id, username, email FROM lab2.users WHERE user_id=999;',
                                    consistency_level=ConsistencyLevel.QUORUM)

# Immediately attempt to read from node2
result = node_2.execute(read_statement)

# Print results
for row in result:
  print(f'user_id: {row.user_id}. username: {row.username}, email: {row.email}')

node_1.shutdown()
node_2.shutdown()