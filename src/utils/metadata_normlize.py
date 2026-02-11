def normalize_metadata(meta: dict) -> dict:
    clean_meta = {}
    for k, v in meta.items():
        if isinstance(v, list):
            clean_meta[k] = ", ".join(map(str, v))
        elif isinstance(v, dict):
            clean_meta[k] = str(v)
        else:
            clean_meta[k] = v
    return clean_meta