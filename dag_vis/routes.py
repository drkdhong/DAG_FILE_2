# dag_vis/routes.py

from flask import render_template, request, jsonify
from database import db, Dag, Node, Edge
from dag_vis.utils import is_dag_acyclic, parse_dag_data
from . import dag_vis_bp

@dag_vis_bp.route('/index')
def index():
    dags = Dag.query.all()
    dag_ids = [d.id for d in dags]
    return render_template('dag_editor.html', dag_ids=dag_ids)

@dag_vis_bp.route('/api/dag/<dag_id>', methods=['GET'])
def get_dag(dag_id):
    dag = Dag.query.get(dag_id)
    if dag:
        return jsonify(dag.to_dict())
    return jsonify({"error": "DAG not found"}), 404

@dag_vis_bp.route('/api/dag', methods=['POST'])
def create_or_update_dag():
    data = request.get_json()
    dag_id, dag_name, dag_description, nodes_data, edges_data = parse_dag_data(data)

    if not dag_id:
        return jsonify({"error": "DAG ID is required"}), 400

    if not is_dag_acyclic(nodes_data, edges_data):
        return jsonify({"error": "DAG contains a cycle. Please fix it."}), 400

    dag = Dag.query.get(dag_id)
    if dag:
        dag.name = dag_name
        dag.description = dag_description
        Node.query.filter_by(dag_id=dag_id).delete()
        Edge.query.filter_by(dag_id=dag_id).delete()
        db.session.commit()
        message = f"DAG '{dag_id}' updated successfully."
    else:
        dag = Dag(id=dag_id, name=dag_name, description=dag_description)
        db.session.add(dag)
        message = f"DAG '{dag_id}' created successfully."

    for node_data in nodes_data:
        node = Node(id=node_data['id'], dag_id=dag_id, label=node_data['label'])
        db.session.add(node)
    for edge_data in edges_data:
        edge = Edge(id=edge_data['id'], dag_id=dag_id, from_node_id=edge_data['from'], to_node_id=edge_data['to'])
        db.session.add(edge)
    db.session.commit()
    return jsonify({"message": message}), 200

@dag_vis_bp.route('/api/dag/<dag_id>', methods=['DELETE'])
def delete_dag(dag_id):
    dag = Dag.query.get(dag_id)
    if dag:
        db.session.delete(dag)
        db.session.commit()
        return jsonify({"message": f"DAG '{dag_id}' deleted successfully."}), 200
    return jsonify({"error": "DAG not found"}), 404