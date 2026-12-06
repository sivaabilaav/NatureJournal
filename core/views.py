
from django.shortcuts import render

from journal.models import Article


# Display the Nature Journal homepage.
def home(request):

    # Select one latest published article from each category.
    category_slugs = [
        'forest',
        'mountains',
        'wildlife',
        'flowers',
    ]

    featured_articles = []

    for slug in category_slugs:

        article = Article.objects.filter(
            category__slug=slug,
            is_published=True
        ).select_related('category').order_by('-created_at').first()

        if article:
            featured_articles.append(article)

    context = {
        'featured_articles': featured_articles,
    }

    return render(request, 'core/home.html', context)


# Display the About page.
def about(request):

    return render(request, 'core/about.html')


# Display the Nature Gallery page.
def gallery(request):

    return render(request, 'core/gallery.html')
