# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel
import time

# Connect to node1
node_1 = Cluster(['127.0.0.1'], port=9042).connect()

# Prepare write statement
write_statement = SimpleStatement('''
                            UPDATE lab2.users
                            SET username='eventualconsistency'
                            WHERE user_id=1''',
                            consistency_level=ConsistencyLevel.ONE)

# Execute onto node1
node_1.execute(write_statement)

node_1.shutdown()
