from account.account import Account

def session(request):
    return {'session': Account(request)}