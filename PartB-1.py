# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra import ConsistencyLevel
from cassandra.query import SimpleStatement
from time import perf_counter

# Connect to cluster
cluster = Cluster(['127.0.0.1'], port=9042)
session = cluster.connect()

# The three consistency levels
CL_LEVELS = [
  ConsistencyLevel.ALL,
  ConsistencyLevel.QUORUM,
  ConsistencyLevel.ONE
]

# Loop through consistency levels
for cl in CL_LEVELS:
  # Measure latency
  start = perf_counter()

  # Prepare statement with consistency level
  statement = SimpleStatement(
    'INSERT INTO lab2.users (user_id, username, email) VALUES (%s, %s, %s);',
    consistency_level=cl
  )
  
  # Insert sample data
  for i in range(200):
    session.execute(statement, (i, f'name{i}', f'{i}@gmail.com'))
    
  elapsed = (perf_counter() - start) * 1000

  # Output Latency reading
  print(f'{ConsistencyLevel.value_to_name[cl]} took {elapsed} ms to complete')

cluster.shutdown()