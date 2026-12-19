from django.http import HttpResponse
from django.shortcuts import redirect


def index(request):
    return redirect('vinyl:vinyl_list')


def robots(request):
    # private app: keep crawlers out of the data areas, leave the login page crawlable
    body = 'User-agent: *\nDisallow: /admin/\nDisallow: /vinyl/\nDisallow: /library/\n'
    return HttpResponse(body, content_type='text/plain')


def llms(request):
    body = (
        '# Vinyl\n\n'
        '> Private personal collection manager for vinyl records and books. '
        'Access requires login; there is no public content.\n\n'
        '## Pages\n\n'
        '- [Login](https://vinyls.axiom4.net/accounts/login/): Sign-in page, the only public page.\n'
    )
    return HttpResponse(body, content_type='text/plain; charset=utf-8')
