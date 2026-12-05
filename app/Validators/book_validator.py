def parse_book_form(form):
    title = form.get("title", "").strip()
    author = form.get("author", "").strip()
    isbn = form.get("isbn", "").strip()
    year_raw = form.get("year", "").strip()
    year = int(year_raw) if year_raw.isdigit() else None

    errors = []
    if not title or not author:
        errors.append("Judul dan penulis wajib diisi.")
    return {"title": title, "author": author, "year": year, "isbn": isbn}, errors
