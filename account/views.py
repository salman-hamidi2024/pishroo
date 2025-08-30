from django.contrib.auth.hashers import make_password
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.shortcuts import render, redirect
from account.account import Account
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from config import utility
import time



User = get_user_model()


def check_phonenumber(request):
    if request.method == "POST":
        session = Account(request)
        phonenumber = request.POST.get('phonenumber')
        print(phonenumber)
        session.add_phonenumber(phonenumber=phonenumber)
        return redirect('account:confirm_code')
            
    return render(request, 'login.html')


def confirm_account(request):
    session = Account(request)
    auth_data = session.get_session_data()
    phonenumber = auth_data.get("phonenumber", "")

    if "code" not in auth_data:
        random_code = utility.random_num()
        session.save_code(code=random_code)
        session.save_time(time.time()) 
        print("کد ساخته شد:", auth_data)
    print("کد ساخته شد:", auth_data)

    if request.method == "POST":
        user_code = "".join([
            request.POST.get("data1", ""),
            request.POST.get("data2", ""),
            request.POST.get("data3", ""),
            request.POST.get("data4", ""),
            request.POST.get("data5", "")
        ])

        real_code = auth_data.get("code")
        created_at = float(auth_data.get("code_time", 0))

        if created_at and time.time() - created_at > 120:
            session.clear_code()
            return render(request, "confirm-code.html", {
                "phonenumber": phonenumber,
                "error": "⏰ کد منقضی شده است. لطفاً دوباره درخواست دهید."
            })
        
        if User.objects.filter(phone_number=phonenumber).exists():
            return redirect('account:completelogin')

        if user_code == real_code:
            session.clear_code()
            if User.objects.filter(phone_number=phonenumber).exists():
                return redirect('account:completelogin')
            return redirect("account:complete_account")  # ✅ مرحله بعد
        else:
            return render(request, "confirm-code.html", {
                "phonenumber": phonenumber,
                "error": "کد وارد شده اشتباه است."
            })
        
        


    context = {
        "phonenumber": phonenumber
    }
    return render(request, "confirm-code.html", context)


def create_account(request):
    session = Account(request)
    auth_data = session.get_session_data()
    phonenumber = auth_data.get("phonenumber", "")
    phone_number = request.POST.get("phone_number") or phonenumber or None

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # چک کردن تطابق پسورد
        if password != confirm_password:
            messages.error(request, "رمز عبور و تایید آن مطابقت ندارند.")
            return render(request, 'signin.html')

        # چک کردن طول پسورد
        if len(password) < 8:
            messages.error(request, "رمز عبور باید حداقل ۸ کاراکتر باشد.")
            return render(request, 'signin.html')

        # چک کردن تکراری بودن ایمیل
        if User.objects.filter(email=email).exists():
            messages.error(request, "این ایمیل قبلاً ثبت شده است.")
            return render(request, 'signin.html')

        # چک کردن تکراری بودن یوزرنیم
        if User.objects.filter(username=username).exists():
            messages.error(request, "این نام کاربری قبلاً گرفته شده است.")
            return render(request, 'signin.html')

        # چک کردن تکراری بودن شماره
        if User.objects.filter(phone_number=phone_number).exists():
            messages.error(request, "این شماره موبایل قبلاً استفاده شده است.")
            return render(request, 'signin.html')

        # ✅ ساخت کاربر
        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            email=email,
            password=password
        )

        login(request, user)  # بعد از ساخت، لاگینش کن
        messages.success(request, "حساب کاربری با موفقیت ساخته شد ✅")
        return redirect('/')

    context = {
        'phone_number' : phone_number
    }
    return render(request, 'signin.html', context)



def completelogin(request):
    if request.method == "POST":
        phone = request.POST["phone"]
        password = request.POST["password"]
        find_user = User.objects.filter(
            Q(phone_number=phone) |
            Q(email=phone)
        )
        if not find_user.exists():
            messages.success(request,'کاربر مورد نظر پیدا نشد!')
            return redirect('/')

        username = find_user[0]
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('/')
        print(user)
    return render(request, "logincomplete.html")




def logout_view(request):
    logout(request)
    messages.success(request, 'از حساب خود خارچ شدید')
    return redirect('/')