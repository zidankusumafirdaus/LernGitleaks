from flask import flash, redirect, render_template, request, session, url_for

from app.Helpers.auth_helpers import safe_next_url
from app.Services import auth_service


def login():
    if request.method == "POST":
        if auth_service.check_credentials(
            request.form.get("username"), request.form.get("password")
        ):
            session["logged_in"] = True
            flash("Login berhasil.", "success")
            nxt = safe_next_url(request.args.get("next"), url_for("books.index"))
            return redirect(nxt)
        flash("Username atau password salah.", "danger")
    return render_template("login.html")


def logout():
    session.clear()
    flash("Anda sudah logout.", "info")
    return redirect(url_for("books.index"))
