from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import ClientFilterForm, ClientModelForm
from .models import Client, Trainer, Exercise, RegistrForExercise


class ClientListView(ListView):
    model = Client
    template_name = 'app.html'
    context_object_name = 'clients'
    paginate_by = 10 # лимит
    def get_queryset(self):
        # поиск по фио
        qs = super().get_queryset()
        self.filter_form = ClientFilterForm(self.request.GET or None)
        if self.filter_form.is_valid():
            data = self.filter_form.cleaned_data
            if data.get('q'):
                qs = qs.filter(full_name__icontains=data['q'])
            if data.get('status'):
                qs = qs.filter(aboniment__status=data['status'])
            if data.get('date_from'):
                qs = qs.filter(aboniment__start_date__gte=data['date_from'])
            if data.get('date_to'):
                qs = qs.filter(aboniment__end_date__lte=data['date_to'])
            if data.get('is_active'):
                qs = qs.filter(aboniment__status__name__iexact='активен')
        return qs.distinct()
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = getattr(self, 'filter_form', ClientFilterForm())
        # сохраняем GET-параметры без page для пагинации
        params = self.request.GET.copy()
        params.pop('page', None)
        context['querystring'] = params.urlencode()
        return context


# Карточка тренера + его занятия
class TrainerDetailView(DetailView):
    model = Trainer
    template_name = 'trainer_detail.html'
    context_object_name = 'trainer'
    def get_queryset(self):
        # специализация и занятия
        return super().get_queryset().select_related('specialization_ID').prefetch_related('exercise_set')


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientModelForm
    template_name = 'client_form.html'
    success_url = reverse_lazy('fitness:client_list')
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Клиент создан.')
        return response
    def form_invalid(self, form):
        messages.error(self.request, 'Проверьте ошибки в форме.')
        return super().form_invalid(form)


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientModelForm
    template_name = 'client_form.html'
    success_url = reverse_lazy('fitness:client_list')
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Клиент обновлён.')
        return response


class ClientDeleteView(DeleteView):
    model = Client
    template_name = 'client_confirm_delete.html'
    success_url = reverse_lazy('fitness:client_list')
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.warning(self.request, 'Клиент удалён.')
        return response