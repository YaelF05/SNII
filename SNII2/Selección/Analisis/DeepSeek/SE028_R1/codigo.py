import random
import threading

_seen_session_ids = set()
_seen_session_ids_lock = threading.Lock()


def getSessionID():
    '''
    Return a random and unique session ID.
    '''
    while True:
        session_id = ''.join(random.choices('0123456789abcdef', k=32))

        with _seen_session_ids_lock:
            if session_id not in _seen_session_ids:
                _seen_session_ids.add(session_id)
                return session_id