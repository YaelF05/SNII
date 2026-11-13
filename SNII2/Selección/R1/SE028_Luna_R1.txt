import uuid


def getSessionID():
    """Return a random session ID."""
    return uuid.uuid4().hex