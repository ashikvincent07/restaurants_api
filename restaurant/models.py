from django.db import models

class Restaurant(models.Model):

    name = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    CATEGORY_OPTIONS = (
        ("veg", "veg"),
        ("non-veg", "non-veg"),
    )

    category = models.CharField(max_length=200, choices=CATEGORY_OPTIONS)

    RATING_OPTIONS = (
        (1,1),(2,2),(3,3),(4,4),(5,5)
    )

    rating = models.PositiveIntegerField(choices=RATING_OPTIONS)

    TYPE_OPTIONS = (
        ("dining", "dining"),
        ("takeaway", "takeaway")
    )

    type = models.CharField(max_length=200, choices=TYPE_OPTIONS)

    online_delievry = models.BooleanField(default=False)

