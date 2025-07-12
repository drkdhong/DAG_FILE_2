# dag_vis/__init__.py

from flask import Blueprint

dag_vis_bp = Blueprint('dag_vis', __name__, template_folder='templates', static_folder='static')

# routes.py의 route가 Blueprint에 잘 등록되도록 import해야 함
from . import routes