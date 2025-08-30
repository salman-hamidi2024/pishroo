from core.core import Core

def session(request):
    return {'session': Core(request)}