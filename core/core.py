class Core:
    def __init__(self, request):
        self.session = request.session

        cart = self.session.get('session_key')

        if "session_key" not in request.session:
            cart = self.session['session_key'] = {}
        
        self.cart = cart
    def add_phonenumber(self, phonenumber):
        phonenumber = str(phonenumber)
        self.cart["auth"] = {"phonenumber":phonenumber}
    
        self.session.modified = True

    def get_session_data(self):
        return self.cart