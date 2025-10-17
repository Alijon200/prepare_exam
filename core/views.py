from django.shortcuts import render, redirect, get_object_or_404
from .forms import XodimForm
from .models import Xodim
from django.db.models import Avg, Min, Max, Count

# Create your views here.
def index(request):
    xodimlar = Xodim.objects.all()
    return render(request, "core/index.html", {"xodimlar": xodimlar})



def create(request):
    form = XodimForm()


    if request.method == "POST":
        form = XodimForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    return render(request, "core/create.html", {"form": form})


def search(request):
    position = request.GET.get("position")
    min = request.GET.get("min")
    max = request.GET.get("max")
    city = request.GET.get("city")

    params = {
        "min": min,
        "max": max,
        "city": city,
        "position": position
    }

    if not position and not min and not max and not city:
        return render(request, "core/search.html", {"xodimlar": []})

    xodimlar = Xodim.objects.all()

    if position:
        xodimlar = xodimlar.filter(position__contains = position)


    if min:
        xodimlar = xodimlar.filter(salary__lt = min)


    if max:
        xodimlar = xodimlar.filter(salary__gt = max)


    if city:
        xodimlar = xodimlar.filter(city__contains = city)


    return render(request, "core/search.html", {"xodimlar": xodimlar, "params": params})


def statistika(request):
   
   soni = Xodim.objects.aggregate(Count("id"))["id__count"]

   ortacha_salary =  Xodim.objects.aggregate(Avg("salary"))["salary__avg"]

   min_salary = Xodim.objects.aggregate(Min("salary"))["salary__min"]

   max_salary = Xodim.objects.aggregate(Max("salary"))["salary__max"]

   stat = {
       "jami": soni,
       "avg": ortacha_salary,
       "min": min_salary,
       "max": max_salary
   }
   return render(request, "core/statistic.html", {"stat": stat})

    

def xodim(request, pk):
    xodim = get_object_or_404(Xodim, id=pk)


    return render(request, "core/xodim.html", {"xodim": xodim})


def edit(request, pk):
    xodim = get_object_or_404(Xodim, id=pk)
    form = XodimForm(instance=xodim)

    if request.method == "POST":
        form = XodimForm(request.POST, instance=xodim)
        if form.is_valid():
            form.save()
            return redirect("index")

    return render(request, "core/edit.html", {"form": form})


def delete(request, pk):
    xodim = get_object_or_404(Xodim, id=pk)
    if request.method == "POST":
        xodim.delete()
        return redirect("index")
    return render(request, "core/delete.html", {"xodim": xodim})
