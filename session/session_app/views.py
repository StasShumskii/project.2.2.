from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import datetime
import zlib
import base64

def hello(request, name, year):
    current_year = datetime.datetime.now().year
    age = current_year - year
    return HttpResponse(f"Hello {name}! Тобі {age} років.")


def hello2(request):
    name = request.GET.get("name", "Guest")
    year = request.GET.get("year")

    current_year = datetime.datetime.now().year

    if year:
        age = current_year - int(year)
    else:
        age = "невідомо"

    return HttpResponse(f"Hello {name}! Тобі {age} років.")

@csrf_exempt
def hello3(request):
    if request.method == "POST":
        name = request.POST.get("name", "Guest")
        year = request.POST.get("year")

        current_year = datetime.datetime.now().year

        if year:
            age = current_year - int(year)
        else:
            age = "невідомо"

        return HttpResponse(f"Hello {name}! Тобі {age} років.")

    return HttpResponse("Надішліть POST-запит із полями 'name' і 'year'.")

@csrf_exempt
def comp_data(request):
    if request.method == "POST":
        data = request.POST.get("data", "")
        compressed = zlib.compress(data.encode())
        encoded = base64.b64encode(compressed).decode()
        return HttpResponse(f"Compressed: {encoded}")

    return HttpResponse("Надішліть POST із параметром 'data'.")


@csrf_exempt
def decomp_data(request):
    if request.method == "POST":
        encoded = request.POST.get("data", "")

        try:
            compressed = base64.b64decode(encoded)
            original = zlib.decompress(compressed).decode()
            return HttpResponse(f"Decompressed: {original}")
        except:
            return HttpResponse("Помилка декомпресії.")

    return HttpResponse("Надішліть POST із параметром 'data'.")