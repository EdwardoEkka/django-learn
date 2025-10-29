from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

@csrf_exempt
def login_view(request):
    if request.method == "POST":
        import json
        from bson import ObjectId

        try:
            data = json.loads(request.body)
            username = data.get("username")
            email = data.get("email")
            password = data.get("password")

            if not username or not email or not password:
                return JsonResponse({"message": "All fields are required"}, status=400)

            db = settings.MONGO_DB
            users = db.users

            # Check if user already exists
            existing_user = users.find_one({"email": email})
            if existing_user:
                return JsonResponse({"message": "User already exists"}, status=400)

            users.insert_one({
                "username": username,
                "email": email,
                "password": password
            })
            return JsonResponse({"message": "User registered successfully!"}, status=201)

        except Exception as e:
            return JsonResponse({"message": f"Error: {e}"}, status=500)

    return JsonResponse({"message": "Only POST method is allowed"}, status=405)
