from django.http import JsonResponse
from django.shortcuts import render
from .mongo import routes, feedback
from django.views.decorators.csrf import csrf_exempt
import json

# HOME PAGE
def home(request):
    return render(request, 'index.html')


# ADD ROUTE
def add_route(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            routes.insert_one(data)
            return JsonResponse({"message": "Route added successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)})
    
    return JsonResponse({"error": "Only POST allowed"})


# ADD FEEDBACK
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def add_feedback(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            print("FEEDBACK DATA RECEIVED:", data)

            feedback.insert_one({
                "name": data.get("name"),
                "message": data.get("feedback")
            })

            print("✅ SAVED TO MONGODB")

            return JsonResponse({"message": "Feedback saved successfully"})
        except Exception as e:
            print("❌ ERROR:", e)
            return JsonResponse({"error": str(e)})

    return JsonResponse({"error": "Only POST allowed"})