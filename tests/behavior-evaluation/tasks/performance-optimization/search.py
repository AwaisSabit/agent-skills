"""Find duplicate names in a list."""


def find_duplicates(names):
    """Return names that appear more than once, in first-seen order."""
    dupes = []
    for i, name in enumerate(names):
        for other in names[i + 1:]:
            if name == other and name not in dupes:
                dupes.append(name)
    return dupes
