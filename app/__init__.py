import os
from flask import Flask
from config import Config


def create_app():
    base_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static")
    )

    app.config.from_object(Config)

    from app.routes import main
    from app.routes.auth import auth
    from app.routes.profile import profile
    from app.routes.sports import sports
    from app.routes.hydration import hydration
    from app.routes.reminders import reminders
    from app.routes.activities import activities
    from app.routes.admin import admin
    from app.routes.courts import courts
    from app.routes.steps import steps
    from app.routes.food_scan import food_scan

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(profile)
    app.register_blueprint(sports)
    app.register_blueprint(hydration)
    app.register_blueprint(reminders)
    app.register_blueprint(activities)
    app.register_blueprint(admin)
    app.register_blueprint(courts)
    app.register_blueprint(steps)
    app.register_blueprint(food_scan)

    return app