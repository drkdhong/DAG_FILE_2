# database.py

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import UniqueConstraint

db = SQLAlchemy()

class Dag(db.Model):
    __tablename__ = 'dags'
    id = db.Column(db.String(100), primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    nodes = db.relationship('Node', backref='dag', lazy=True, cascade="all, delete-orphan")
    edges = db.relationship('Edge', backref='dag', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "nodes": [node.to_dict() for node in self.nodes],
            "edges": [edge.to_dict() for edge in self.edges]
        }

class Node(db.Model):
    __tablename__ = 'nodes'
    id = db.Column(db.String(100), primary_key=True)
    dag_id = db.Column(db.String(100), db.ForeignKey('dags.id'), primary_key=True)
    label = db.Column(db.String(255), nullable=False)
    __table_args__ = (UniqueConstraint('id', 'dag_id', name='_node_id_dag_id_uc'),)

    def to_dict(self):
        return {
            "id": self.id,
            "label": self.label
        }

class Edge(db.Model):
    __tablename__ = 'edges'
    id = db.Column(db.String(100), primary_key=True)
    dag_id = db.Column(db.String(100), db.ForeignKey('dags.id'), primary_key=True)
    from_node_id = db.Column(db.String(100), nullable=False)
    to_node_id = db.Column(db.String(100), nullable=False)
    __table_args__ = (UniqueConstraint('id', 'dag_id', name='_edge_id_dag_id_uc'),)

    def to_dict(self):
        return {
            "id": self.id,
            "from": self.from_node_id,
            "to": self.to_node_id,
            "arrows": "to"
        }