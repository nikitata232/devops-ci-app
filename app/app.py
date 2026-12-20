"""HTTP-приложение для проверки CI/CD."""

from flask import Flask, jsonify


def create_app():
    """Создаёт экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает статус для проверки готовности."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает название службы и установленную версию."""
        return jsonify(service="devops-ci-app", version="1.0.0", status="running")

    return application


app = create_app()
