"""
Renders the public storefront to static HTML in dist/ for Netlify.

Netlify can run Python while building but not to answer requests, so this
seeds a throwaway SQLite database with the sample catalogue, renders the home,
listing, category and product pages through Django, and saves the result.
Anything that needs a live server (accounts, cart, checkout, wishlist, search,
filters, admin) gets a page saying it is unavailable.
"""
import os
import secrets
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
SORTS = ('newest', 'price_low', 'price_high', 'popular', 'rating')

# Listing pages are stored per sort order and page number, because a static
# file cannot vary by query string. Each rule is written for /products and for
# /products/category/:slug. The first match wins, so rules with more parameters
# come first.
LISTING_RULES = (
    # Search and filters need the live database.
    ('min_price=:min max_price=:max in_stock=:stock sort=:sort', '/404.html', '404!'),
    ('min_price=:min max_price=:max sort=:sort', '/404.html', '404!'),
    ('q=:q sort=:sort', '/404.html', '404!'),
    ('q=:q', '/404.html', '404!'),
    ('page=:page sort=:sort', '/listing{path}/:sort/:page/', '200!'),
    ('sort=:sort', '/listing{path}/:sort/1/', '200!'),
    ('page=:page', '/listing{path}/newest/:page/', '200!'),
)

UNAVAILABLE_PAGE = """{% extends 'base.html' %}
{% block title %}Not available — ShopSphere{% endblock %}
{% block content %}
<div class="container text-center py-5">
    <h1 class="h3 fw-bold">This page isn't available</h1>
    <p class="text-secondary">This is a browse-only version of the store. Accounts, cart,
    checkout, wishlist, search and price filters are turned off here.</p>
    <a href="{% url 'catalog:product_list' %}" class="btn btn-primary rounded-pill px-4">Browse products</a>
</div>
{% endblock %}
"""


def configure(database):
    # Always use the throwaway database, even if real credentials are set:
    # seeding creates demo accounts with publicly known passwords.
    os.environ.update(
        DJANGO_SETTINGS_MODULE='config.settings',
        DEBUG='False',
        SECRET_KEY=secrets.token_urlsafe(50),
    )
    sys.path.insert(0, str(ROOT))

    import django
    from django.conf import settings
    settings.DATABASES['default']['ENGINE'] = 'django.db.backends.sqlite3'
    settings.DATABASES['default']['NAME'] = database
    settings.MEDIA_ROOT = DIST / 'media'  # seeding writes product images here
    django.setup()


def write(path, content):
    target = DIST / path.strip('/')
    if not target.suffix:
        target = target / 'index.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)


def render_site():
    from django.core.management import call_command
    from django.template import engines
    from django.test import Client, RequestFactory
    from django.test.utils import setup_test_environment
    from django.contrib.auth.models import AnonymousUser
    from django.contrib.sessions.backends.db import SessionStore
    from django.urls import reverse
    from apps.catalog.models import Category, Product

    call_command('migrate', interactive=False, verbosity=0)
    call_command('seed_data')

    setup_test_environment()  # lets responses expose their template context
    client = Client()

    def fetch(url, params=None):
        response = client.get(url, params)
        if response.status_code != 200:
            raise SystemExit(f'{url} {params or ""} returned {response.status_code}')
        return response

    pages = [reverse('catalog:home')]
    pages += [reverse('catalog:product_detail', args=[p.slug]) for p in Product.objects.filter(is_active=True)]
    for url in pages:
        write(url, fetch(url).content)

    listings = [reverse('catalog:product_list')]
    listings += [reverse('catalog:product_list_by_category', args=[c.slug]) for c in Category.objects.all()]
    for url in listings:
        write(url, fetch(url).content)
        for sort in SORTS:
            first = fetch(url, {'sort': sort})
            write(f'/listing{url}{sort}/1', first.content)
            for number in range(2, first.context['page_obj'].paginator.num_pages + 1):
                write(f'/listing{url}{sort}/{number}', fetch(url, {'sort': sort, 'page': number}).content)

    request = RequestFactory().get('/404.html')
    request.user = AnonymousUser()
    request.session = SessionStore()
    write('/404.html', engines['django'].from_string(UNAVAILABLE_PAGE).render({}, request).encode())

    rules = [
        f'{path}  {query}  {target.format(path=path)}  {status}'
        for path in ('/products', '/products/category/:slug')
        for query, target, status in LISTING_RULES
    ]
    (DIST / '_redirects').write_text('\n'.join(rules) + '\n')

    print(f'Rendered {len(pages)} pages and {len(listings)} listings to {DIST}')


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(ROOT / 'static', DIST / 'static')
    shutil.copytree(ROOT / 'media', DIST / 'media')
    with tempfile.TemporaryDirectory() as tmp:
        configure(os.path.join(tmp, 'build.sqlite3'))
        render_site()


if __name__ == '__main__':
    main()
