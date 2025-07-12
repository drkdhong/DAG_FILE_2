# run_app.py

from flask import Flask, redirect, url_for
from config import Config
from database import db
from dag_vis import dag_vis_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    app.register_blueprint(dag_vis_bp, url_prefix='/dag_vis')

    @app.route('/')
    def root_redirect():
        return redirect(url_for('dag_vis.index'))

    with app.app_context():
        db.create_all()
        print("Database tables created (if not already existing).")
    return app

if __name__ == '__main__':
    app = create_app()
    print(app.url_map)  # <-- 엔드포인트 등록 상황을 확인하고 싶을 때
    app.run(debug=True, host='0.0.0.0', port=5000)