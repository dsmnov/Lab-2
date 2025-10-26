# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster

# Connect to node 3 once restarted and check results of convergence and conflicts
node_3 = Cluster(['127.0.0.1'], port=9242).connect()

# Read results of convergence test
result_1 = node_3.execute('SELECT user_id, username, email FROM lab2.users WHERE user_id = 456;')

# Read results of conflict test
result_2 = node_3.execute('SELECT user_id, username, email FROM lab2.users WHERE user_id = 1;')

# Print results
for row in result_1:
  print(f'user_id: {row.user_id}. username: {row.username}, email: {row.email}')

# Print results
for row in result_2:
  print(f'user_id: {row.user_id}. username: {row.username}, email: {row.email}')

node_3.shutdown()