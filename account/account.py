class Account:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('auth_session')

        if cart is None:
            cart = self.session['auth_session'] = {}
        
        self.cart = cart

    def add_phonenumber(self, phonenumber):
        self.cart["phonenumber"] = str(phonenumber)
        self.session.modified = True
    
    def save_code(self, code):
        self.cart["code"] = str(code)
        self.session.modified = True

    def save_time(self, t):
        self.cart["code_time"] = str(t)  # ذخیره به صورت str
        self.session.modified = True

    def clear_code(self):
        self.cart.pop("code", None)
        self.cart.pop("code_time", None)
        self.session.modified = True

    def get_session_data(self):
        return self.cart
