from django.shortcuts import render

def convert_temperature(request):
    result = None
    if request.method == "POST":
        temp = float(request.POST.get("temperature"))
        scale = request.POST.get("scale")

        if scale == "Celsius":
            c = temp
            f = (c * 9/5) + 32
            k = c + 273.15
        elif scale == "Fahrenheit":
            f = temp
            c = (f - 32) * 5/9
            k = c + 273.15
        elif scale == "Kelvin":
            k = temp
            c = k - 273.15
            f = (c * 9/5) + 32

        result = {"Celsius": round(c, 2), "Fahrenheit": round(f, 2), "Kelvin": round(k, 2)}

    return render(request, "convert.html", {"result": result})
