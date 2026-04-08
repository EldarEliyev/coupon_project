from django.shortcuts import render, redirect
from .models import Coupon
from .scraper import CouponScraper


def coupon_list(request):
    coupons = Coupon.objects.all().order_by('-created_at')
    return render(request,  'coupons/index.html',  {'coupons':  coupons})


def run_scraper(request):
    Coupon.objects.all().delete()

    new_data = CouponScraper.get_data()
    for item in new_data:
        Coupon.objects.create(
            store_name=item['store'],
            discount_rate=item['discount'],
            code=item['code'],
            description=item['desc'],
            expiry_date=item['expiry'],
            link=item['link']

        )

    return redirect('home')

    