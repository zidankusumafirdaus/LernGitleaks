from functools import wraps

from flask import flash, redirect, request, session, url_for


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("logged_in"):
            flash("Silakan login dulu.", "warning")
            return redirect(url_for("auth.login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def safe_next_url(raw, fallback):
    # Tolak URL absolut/protocol-relative (//evil.com) agar tidak open redirect.
    if raw and raw.startswith("/") and not raw.startswith("//"):
        return raw
    return fallback
