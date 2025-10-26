# Imports
from gevent import monkey; monkey.patch_all()
from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement
from cassandra import ConsistencyLevel

# Create two seperate connections to two nodes in the network (node_3 will be down for this)
node_1 = Cluster(['127.0.0.1'], port=9042).connect()

# Prepare statement
statement = SimpleStatement('''
                            UPDATE lab2.users
                            SET username='node1conflict'
                            WHERE user_id=1;
                          ''', consistency_level=ConsistencyLevel.QUORUM)

# Conflict resolution test, node 1 and node 2 write to same key, check result on node 3 also
node_1.execute(statement)

node_1.shutdown()