def normalize_path(path):
    # converte backslash → slash
    path = path.replace("\\", "/")
    # racchiude il percorso tra apici singoli
    return f"file://{path}"
