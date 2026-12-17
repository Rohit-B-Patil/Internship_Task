from django.shortcuts import render


def show_invoices(request):
    data = {
        'customer_name': 'Rohit',
        'invoice_total': 23000,
    }
    return render(request, "cust_name.html", data)
