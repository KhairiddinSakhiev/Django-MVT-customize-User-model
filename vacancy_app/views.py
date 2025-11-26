from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from django.http import HttpResponseForbidden, HttpResponse, Http404
from .models import *
from django.contrib.auth.decorators import permission_required, login_required



def vacancy_list_view(request):
    vacancies = Vacancy.objects.all().order_by("-id")
    q = request.GET.get("search", None)
    if q:
        vacancies = vacancies.filter(title__icontains=q)
    
    from_salary = request.GET.get("from_salary", None)
    if from_salary:
        vacancies = vacancies.filter(salary__gte=from_salary)
    
    to_salary = request.GET.get("to_salary", None)
    if from_salary:
        vacancies = vacancies.filter(salary__lte=to_salary)
        
    return render(request, "vacancy_list.html", context={"vacancies": vacancies})


def application_create_view(request, vacancy_id):
    vacancy =  Vacancy.objects.filter(id = vacancy_id).first()
    phone_country_codes = PhoneCountryCode.objects.all()
    if not vacancy:
        return HttpResponse('404 Vacancy not found')
    if request.method == "GET":
        print("Second step GET method")
        return render(request, "application_create.html", context={"country_code_list":phone_country_codes})
    elif request.method == "POST":
        print("Third step POST method")
        fullname = request.POST.get("fullname", None)
        country_code = request.POST.get("country_code", None)
        phone_number = request.POST.get("phone_number", None)
        cv = request.FILES.get("cv", None)
        description = request.POST.get('description', None)
        if not cv and not description:
            return render(request, "application_create.html", context={"error":"You should give information about your self", 
                                                                "fullname":fullname, "phone_number":phone_number,
                                                                "description":description, "country_code_list":phone_country_codes})
            # return HttpResponse('You should give information about your self')
        if not phone_number or not fullname or not country_code:
            return render(request, "application_create.html", context={"error":"phone nuber and fullname must be set", 
                                                                "fullname":fullname, "phone_number":phone_number,
                                                                "description":description, "country_code_list":phone_country_codes})
        if len(phone_number) < 9:
            return render(request, "application_create.html", context={"error":"Len of phone number equal to 9 digits", 
                                                                "fullname":fullname, "phone_number":phone_number,
                                                                "description":description, "country_code_list":phone_country_codes})
        application = Applications(fullname=fullname, phone_number=country_code+phone_number, cv=cv, description=description,vacancy=vacancy)
        # Aplication.objects.create(fullname=fullname, phone_number=country_code+phone_number, cv=cv, description=description,vacancy=vacancy)
        application.save()
        return redirect('/')
    

def vacancy_detail_view(request, pk):
    vacancy = Vacancy.objects.filter(id=pk).first()
    if not vacancy:
        return HttpResponse("404 vacancy with this id not found")
    return render(request, "vacancy_detail.html", context={"vacancy":vacancy})
   
    
def vacancy_update_view(request, pk):
    if not request.user.is_authenticated:
        return HttpResponseForbidden("Login required!")
    vacancy = get_object_or_404(Vacancy, pk=pk)
    print("permission: ",request.user.has_perm("vacancy_app.change_vacancy"))
    if not request.user.has_perm("vacancy_app.change_vacancy"):
        return HttpResponseForbidden("You don't have access to edit vacancy")
    
    if request.method == "GET":
        work_format = dict(Vacancy.WORK_FORMAT) 
        print(work_format)       
        return render(request, "vacancy_update.html", context={"vacancy":vacancy, "work_format":work_format})
    elif request.method == "POST":
        title = request.POST.get("title", vacancy.title)
        work_format = request.POST.get("work_format", vacancy.work_type)
        description = request.POST.get('description', vacancy.description)
        company_name = request.POST.get('company_name', vacancy.company_name)
        vacancy.title = title
        vacancy.work_type = work_format
        vacancy.description=description
        vacancy.company_name=company_name
        vacancy.save()
        return redirect(f"/{pk}")
    



def custom_permission_required(permissions:list):
    def has_perm(func):
        def wrapper(request, *args, **kwargs):
            role_permissions = set(request.user.groups.values_list("permissions__codename", flat=True))
            user_permissions = role_permissions | set(request.user.user_permissions.values_list("codename", flat=True))
            print(user_permissions)
            for req_per in permissions:
                print(req_per, user_permissions)
                if not req_per in user_permissions:
                    return HttpResponseForbidden("You don't have access!")
            response = func(request, *args, **kwargs)
            return response
        return wrapper
    return has_perm
            



# @permission_required(["vacancy_app.delete_vacancy"], raise_exception=True)
@custom_permission_required(permissions=["change_vacancy"])
def vacancy_delete_view(request, pk):
    if request.user.is_authenticated:
        vacancy = Vacancy.objects.filter(id=pk).first()
        if not vacancy:
            return HttpResponse("404 vacancy with this id not found")
        try:
            return render(request, 'vacancy_confirm__delete.html', context={"reply":"Do you really want to delete this vacancy", 'vacancy':vacancy})
        except Exception as er:
            return HttpResponse(str(er))
    return redirect("login")
    