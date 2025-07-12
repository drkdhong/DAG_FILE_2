# dag_vis/utils.py

import networkx as nx

def is_dag_acyclic(nodes_data, edges_data):
    G = nx.DiGraph()
    for node in nodes_data:
        G.add_node(node['id'])
    for edge in edges_data:
        G.add_edge(edge['from'], edge['to'])
    try:
        nx.find_cycle(G)
        return False
    except nx.NetworkXNoCycle:
        return True

def parse_dag_data(data):
    dag_id = data.get('id')
    dag_name = data.get('name', dag_id)
    dag_description = data.get('description', '')
    nodes_data = data.get('nodes', [])
    edges_data = data.get('edges', [])
    return dag_id, dag_name, dag_description, nodes_data, edges_data