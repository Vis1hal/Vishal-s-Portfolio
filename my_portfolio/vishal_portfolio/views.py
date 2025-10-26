from django.shortcuts import render, redirect
from django.core.mail import send_mail, BadHeaderError
from django.contrib import messages


from my_portfolio import settings

# Home page
def home(request):
    return render(request, 'index.html')

# About page (optional)
def about(request):
    return render(request, 'about.html')

# Contact page with form handling
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')       # User's email
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        full_message = f"Message from {name} ({email}):\n\n{message}"

        try:
            send_mail(
                subject,
                full_message,
                'vishaljhariya985@gmail.com',       # Always your Gmail
                ['vishaljhariya985@gmail.com'],     # Admin email
                fail_silently=False,
                reply_to=[email],               # User email for replying
            )
            messages.success(request, 'Your message has been sent. Thank you!')
        except BadHeaderError:
            messages.error(request, 'Invalid header found.')
        except Exception as e:
            messages.error(request, f'Error sending email: {e}')

        return redirect('contact')
    return render(request, 'index.html')