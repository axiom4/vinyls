from django.http import HttpResponse
from django.shortcuts import redirect


def index(request):
    return redirect('vinyl:vinyl_list')


def robots(request):
    # private app: keep crawlers out of the data areas, leave the login page crawlable
    body = 'User-agent: *\nDisallow: /admin/\nDisallow: /vinyl/\nDisallow: /library/\n'
    return HttpResponse(body, content_type='text/plain')
