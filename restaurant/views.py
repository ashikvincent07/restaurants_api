from django.shortcuts import render

from django.views.generic import View
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.utils.decorators import method_decorator

from json import loads

from restaurant.models import Restaurant




@method_decorator(csrf_exempt, name="dispatch")
class RestaurantCreateListView(View):

    def get(self, request, *args, **kwargs):

        data = list(Restaurant.objects.values())

        return JsonResponse({"message" : data, "status" : "200ok"})
    
    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        Restaurant.objects.create(**data)

        return JsonResponse({"message" : "created", "status" : "200ok"})
    



@method_decorator(csrf_exempt, name="dispatch")
class RestaurantRetrieveUpdateDelete(View):

    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        qs = Restaurant.objects.get(id=id)
        data = {"id" : qs.id, "name" : qs.name, "location" : qs.location, "category" : qs.category, "rating" : qs.rating, "type" : qs.type, "online_delievry" : qs.online_delievry}

        return JsonResponse({"message" : data, "status" : "200ok"})


    def put(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data = loads(request.body)

        Restaurant.objects.filter(id=id).update(**data)

        return JsonResponse({"message" : "updated", "status" : "200ok"})
    

    def delete(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        Restaurant.objects.filter(id=id).delete()

        return JsonResponse({"message" : "deleted", "status" : "200ok"})