from django.shortcuts import render, redirect
from django.views import View
from .models import Record
from .forms import RecordForm

class HomeView(View):
    template_name = 'records/home.html'

    def get(self, request):
        form = RecordForm()
        records = Record.objects.all()
        return render(request, self.template_name, {'form': form, 'records': records})

    def post(self, request):
        form = RecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        records = Record.objects.all()
        return render(request, self.template_name, {'form': form, 'records': records})
