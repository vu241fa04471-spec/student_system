from django.shortcuts import render


def home(request):
	return render(request, 'assignments/home.html')


def events(request):
	return render(request, 'assignments/events.html')


def dashboard(request):
	return render(request, 'assignments/dashboard.html')
