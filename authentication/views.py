from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User
from validate_email_address import validate_email
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse
from helpers.decorators import user_auth_user_should_not_access
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from .utils import generate_token
from django.core.mail import EmailMessage
from django.conf import settings
import threading
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.forms import SetPasswordForm



class EmailThread(threading.Thread):
    def __init__(self, email):
        self.email = email
        super().__init__()

    def run(self):
        self.email.send()


def send_activation_email(user, request):
    """Send account activation email."""
    current_site = get_current_site(request)
    email_subject = 'Activate your account'
    email_body = render_to_string('authentication/activate.html', {
        'user': user,
        'domain': current_site,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': generate_token.make_token(user),
    })

    # Prepare and send the email
    email = EmailMessage(
        subject=email_subject,
        body=email_body,
        from_email=settings.EMAIL_FROM_USER,
        to=[user.email]
    )
    
    if not settings.TESTING:  # Only send email if not in testing mode
        EmailThread(email).start()


@user_auth_user_should_not_access
def register(request):
    """Handle user registration."""
    if request.method == "POST":
        context = {'has_error': False, 'data': request.POST}
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        # Validate inputs
        if not password:
            messages.add_message(request, messages.ERROR, 'Password is required')
            context['has_error'] = True
        elif len(password) < 6:
            messages.add_message(request, messages.ERROR, 'Password should be at least 6 characters')
            context['has_error'] = True

        if not password2:
            messages.add_message(request, messages.ERROR, 'Password confirmation is required')
            context['has_error'] = True
        elif password != password2:
            messages.add_message(request, messages.ERROR, 'Password mismatch')
            context['has_error'] = True

        if not email:
            messages.add_message(request, messages.ERROR, 'Email is required')
            context['has_error'] = True
        elif not validate_email(email):
            messages.add_message(request, messages.ERROR, 'Enter a valid email address')
            context['has_error'] = True

        if not username:
            messages.add_message(request, messages.ERROR, 'Username is required')
            context['has_error'] = True

        if User.objects.filter(username=username).exists():
            messages.add_message(request, messages.ERROR, 'Username is taken, choose another one')
            context['has_error'] = True

        if User.objects.filter(email=email).exists():
            messages.add_message(request, messages.ERROR, 'Email is taken, choose another one')
            context['has_error'] = True

        if context['has_error']:
            return render(request, 'authentication/register.html', context)

        # Create new user and send activation email
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        send_activation_email(user, request)

        messages.add_message(request, messages.SUCCESS, 'We sent you an email to verify your account')
        return redirect('login')

    return render(request, 'authentication/register.html')


@user_auth_user_should_not_access
def login_user(request):
    """Handle user login."""
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Attempt to authenticate the user
        user = authenticate(request, username=username, password=password)

        if not user:
            messages.add_message(request, messages.ERROR, 'Invalid credentials')
            return render(request, 'authentication/login.html', {'username': username})

        # Check email verification
        if not user.is_email_verified:
            messages.add_message(request, messages.ERROR, 'Email is not verified, please check your email inbox')
            return render(request, 'authentication/login.html', {'username': username})

        # Log the user in and redirect
        login(request, user)
        messages.add_message(request, messages.SUCCESS, f'Welcome {user.username}')

        return redirect('lecture_list')  # Redirect to the lecture list page

    return render(request, 'authentication/login.html')



def logout_user(request):
    """Handle user logout."""
    logout(request)
    messages.add_message(request, messages.SUCCESS, 'Successfully logged out')
    return redirect(reverse('login'))


def activate_user(request, uidb64, token):
    """Activate the user's email."""
    try:
        uid = force_bytes(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user and generate_token.check_token(user, token):
        user.is_email_verified = True
        user.save()

        messages.add_message(request, messages.SUCCESS, 'Email verified, you can now login')
        return redirect(reverse('login'))

    messages.add_message(request, messages.ERROR, 'Activation link is invalid or expired.')
    return render(request, 'authentication/activate-failed.html', {"user": user})



def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()

        if user:
            # Generate the password reset token
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(str(user.pk).encode('utf-8'))

            # Get current site
            current_site = get_current_site(request)

            # Create the reset link
            reset_link = current_site.domain + f"/password-reset/{uid}/{token}/"

            # Send the email
            subject = "Password Reset Request"
            message = render_to_string('authentication/password_reset.html', {
                'user': user,
                'reset_link': reset_link,
            })
            send_mail(subject, message, 'no-reply@yourdomain.com', [user.email])

            messages.success(request, "A password reset link has been sent to your email address.")
            return redirect('login')  # Redirect to login page after email is sent
        else:
            messages.error(request, "No account associated with that email.")
            return redirect('forgot_password')
    
    return render(request, 'authentication/forgot_password.html')



from django.contrib.auth import get_user_model


User = get_user_model()  # Dynamically get the custom User model

def password_reset_confirm(request, uidb64, token):
    try:
        # Decode the uid to get the user id
        uid = urlsafe_base64_decode(uidb64).decode('utf-8')
        user = User.objects.get(pk=uid)

        # Check if the token is valid
        if default_token_generator.check_token(user, token):
            if request.method == 'POST':
                form = SetPasswordForm(user, request.POST)
                if form.is_valid():
                    form.save()
                    messages.success(request, "Your password has been reset successfully.")
                    return redirect('login')  # Redirect to login page after success
            else:
                form = SetPasswordForm(user)
            return render(request, 'authentication/password_confirm.html', {'form': form})

        else:
            messages.error(request, "Invalid or expired password reset token.")
            return redirect('login')

    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        # Handle various exceptions that can happen during decoding or user retrieval
        messages.error(request, "Invalid reset link.")
        return redirect('login')

def resend_activation(request):
    if request.method == "POST":
        email = request.POST.get("email")
        try:
            user = User.objects.get(email=email)
            if user.is_active:
                messages.info(request, "Your account is already activated.")
                return redirect("login")

            # Generate activation token
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            domain = get_current_site(request).domain
            activation_link = f"http://{domain}/activate-user/{uid}/{token}/"

            # Send email
            subject = "Resend Activation Email"
            message = render_to_string('email/activation_email.html', {
                'user': user,
                'activation_link': activation_link,
            })
            send_mail(subject, message, 'your_email@gmail.com', [user.email], fail_silently=False)

            messages.success(request, "Activation email has been resent. Check your inbox.")
            return redirect("login")
        except User.DoesNotExist:
            messages.error(request, "No account found with that email.")
            return redirect("resend-activation")

    return render(request, "authentication/activation.html")
