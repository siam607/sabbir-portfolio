from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import render

from .forms import ContactMessageForm
from .models import (
    BlogArticle,
    Experience,
    FocusArea,
    PaymentOption,
    PortfolioGalleryImage,
    PortfolioProfile,
    Project,
    ServiceOffer,
    Skill,
)


def home(request):
    return render(request, 'index.html', {
        'profile': PortfolioProfile.objects.get(key='main'),
        'focus_areas': FocusArea.objects.filter(is_published=True),
        'skills': Skill.objects.filter(is_published=True),
        'projects': Project.objects.filter(is_published=True),
        'services': ServiceOffer.objects.filter(is_published=True),
        'featured_services': ServiceOffer.objects.filter(
            is_published=True,
            show_in_summary=True,
        ),
        'experiences': Experience.objects.filter(is_published=True),
        'articles': BlogArticle.objects.filter(is_published=True),
        'gallery_images': PortfolioGalleryImage.objects.filter(is_published=True),
        'payment_options': PaymentOption.objects.filter(is_active=True),
    })


def _is_rate_limited(request, action, limit):
    client_ip = request.META.get('REMOTE_ADDR', 'unknown')
    cache_key = f'main_app:rate_limit:{action}:{client_ip}'
    request_count = cache.get(cache_key, 0)
    if request_count >= limit:
        return True

    cache.set(cache_key, request_count + 1, timeout=60)
    return False


def contact_submit(request):
    if request.method != 'POST':
        return JsonResponse({'detail': 'Only POST requests are allowed.'}, status=405)
    if _is_rate_limited(request, 'contact', limit=5):
        return JsonResponse({'detail': 'Too many messages. Please try again later.'}, status=429)

    form = ContactMessageForm(request.POST)
    if not form.is_valid():
        return JsonResponse(
            {'detail': 'Please check the submitted fields.', 'errors': form.errors.get_json_data()},
            status=400,
        )

    form.save()
    return JsonResponse(
        {'message': 'Thanks for your message. I will get back to you soon.'},
        status=201,
    )
