from flask import Blueprint

from app.Controllers import book_controller

books_bp = Blueprint("books", __name__)

books_bp.add_url_rule("/", "index", book_controller.index)
books_bp.add_url_rule("/books/new", "create", book_controller.create, methods=["GET", "POST"])
books_bp.add_url_rule(
    "/books/<int:book_id>/edit", "update", book_controller.update, methods=["GET", "POST"]
)
books_bp.add_url_rule(
    "/books/<int:book_id>/delete", "delete", book_controller.delete, methods=["POST"]
)
