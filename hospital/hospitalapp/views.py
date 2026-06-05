from django.shortcuts import render, redirect
from .models import Doctor, Patient, Appointment


def home(request):

    doctors = Doctor.objects.all()
    patients = Patient.objects.all()
    appointments = Appointment.objects.all()

    context = {
        'doctors': doctors,
        'patients': patients,
        'appointments': appointments
    }

    return render(request, 'home.html', context)


def add_doctor(request):

    if request.method == 'POST':

        name = request.POST['name']
        department = request.POST['department']

        Doctor.objects.create(
            name=name,
            department=department
        )

        return redirect('home')

    return render(request, 'add_doctor.html')


def add_patient(request):

    if request.method == 'POST':

        name = request.POST['name']
        age = request.POST['age']
        disease = request.POST['disease']

        Patient.objects.create(
            name=name,
            age=age,
            disease=disease
        )

        return redirect('home')

    return render(request, 'add_patient.html')


def add_appointment(request):

    if request.method == 'POST':

        patient = request.POST['patient']
        doctor = request.POST['doctor']
        date = request.POST['date']

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            date=date
        )

        return redirect('home')

    return render(request, 'add_appointment.html')
