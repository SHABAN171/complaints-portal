from django.http import JsonResponse

def complaint_list(request):
    return JsonResponse({
        "message": "This is the Complaints API",
        "complaints": [
            {"id": 1, "title": "No water supply"},
            {"id": 2, "title": "Street lights not working"}
        ]
    })

