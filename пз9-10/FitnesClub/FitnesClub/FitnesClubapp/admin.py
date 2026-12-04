from django.contrib import admin
from .models import (
    Client, Aboniment, Status, Type, Specialization,
    Trainer, Weekday, Hallroom, Exercise, RegistrForExercise
)


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Weekday)
class WeekdayAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Hallroom)
class HallroomAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'email', 'birth_date')
    list_filter = ('birth_date',)
    search_fields = ('full_name', 'phone', 'email')
    ordering = ('full_name',)



@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'specialization_ID')
    list_filter = ('specialization_ID',)
    search_fields = ('full_name', 'phone')
    ordering = ('full_name',)
    list_select_related = ('specialization_ID',)
    autocomplete_fields = ('specialization_ID',)



@admin.register(Aboniment)
class AbonimentAdmin(admin.ModelAdmin):
    list_display = ('id', 'client_ID', 'type_ID', 'start_date', 'end_date', 'status')
    list_filter = ('status', 'type_ID', 'start_date')
    search_fields = ('client_ID__full_name',)
    ordering = ('-start_date',)
    list_select_related = ('client_ID', 'type_ID', 'status')
    autocomplete_fields = ('client_ID',)

    readonly_fields = ('id',)
    fieldsets = (
        ('Клиент и тип', {
            'fields': ('client_ID', 'type_ID')
        }),
        ('Период действия', {
            'fields': ('start_date', 'end_date')
        }),
        ('Статус', {
            'fields': ('status',)
        }),
    )


    @admin.action(description="Отметить выбранные абонементы как активные")
    def make_active(self, request, queryset):
        active_status = Status.objects.filter(name__iexact='Активен').first()
        if active_status:
            updated = queryset.update(status=active_status)
            self.message_user(request, f"Успешно обновлено абонементов: {updated}")
        else:
            self.message_user(request, "Статус 'Активен' не найден в базе!", level='error')

    actions = ('make_active',)



@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'weekday_ID', 'timeExercise', 'hallroom_ID', 'trainer_ID')
    list_filter = ('weekday_ID', 'hallroom_ID', 'trainer_ID')
    search_fields = ('name', 'trainer_ID__full_name')
    ordering = ('weekday_ID', 'timeExercise')
    list_select_related = ('weekday_ID', 'hallroom_ID', 'trainer_ID')
    autocomplete_fields = ('trainer_ID', 'hallroom_ID', 'weekday_ID')



@admin.register(RegistrForExercise)
class RegistrForExerciseAdmin(admin.ModelAdmin):
    list_display = ('id', 'client_ID', 'exercise_ID')
    list_filter = ('exercise_ID',)
    search_fields = ('client_ID__full_name', 'exercise_ID__name')
    list_select_related = ('client_ID', 'exercise_ID')
    autocomplete_fields = ('client_ID', 'exercise_ID')