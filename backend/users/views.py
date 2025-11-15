from django.http import JsonResponse

def user_list(request):
    return JsonResponse({
        "message": "This is the Users API",
        "users": [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"}
        ]
    })
