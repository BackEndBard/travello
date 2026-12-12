from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render
from .models import Destination, Enquiry


def index(request):
    destinations = Destination.objects.all()
    return render(request, "index.html", {"dests": destinations})


def about(request):
    return render(request, "about.html")


def destinations_page(request):
    destinations = Destination.objects.all()
    return render(request, "destinations.html", {"destinations": destinations})


def news(request):
    return render(request, "news.html")


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            Enquiry.objects.create(name=name, email=email, message=message)
            messages.success(request, "Aapka message save ho gaya hai.")
            return redirect("contact")
        messages.error(request, "Kripya naam, email aur message bharein.")

    return render(request, "contact.html")


def city_detail(request, city_name):
    dest = Destination.objects.filter(name__iexact=city_name).first()
    return render(request, f"{city_name.lower()}.html", {"destination": dest})


CITY_PAGES = {'pune', 'hyderabad', 'bangalore', 'jodhpur', 'jaipur', 'mumbai', 'surat'}
CITY_ALIASES = {'bengaluru': 'bangalore', 'bengalore': 'bangalore', 'bangalore': 'bangalore'}


@login_required(login_url='/accounts/login/')
def city_page(request, name):
    key = name.split('-')[0]            # "surat-city" -> "surat"
    key = CITY_ALIASES.get(key, key)    # "bengaluru" -> "bangalore"
    if key not in CITY_PAGES:
        raise Http404('No page for this city yet')
    return render(request, f'{key}.html')