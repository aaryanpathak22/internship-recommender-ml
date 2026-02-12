def format_skills(skills_raw):
    if isinstance(skills_raw, list):
        return [s.strip().lower() for s in skills_raw]
    return [s.strip().lower() for s in skills_raw.split(",")]
