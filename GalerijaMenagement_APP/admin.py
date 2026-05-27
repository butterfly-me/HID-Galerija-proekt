from django.contrib import admin
from django.utils import timezone
from .models import Umetnici, Izlozbi, Dela


@admin.register(Izlozbi)
class IzlozbiAdmin(admin.ModelAdmin):
    # Супер-корисниците ги гледаат САМО изложбите што следат (идни)
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            # Само идни изложби или оние што се денес
            return qs.filter(datum__gte=timezone.now())

        # Уметниците гледаат само изложби каде имаат свои дела
        if Umetnici.objects.filter(user=request.user).exists():
            umetnik = Umetnici.objects.get(user=request.user)
            return qs.filter(dela__avtor=umetnik).distinct()

        return qs.none()


@admin.register(Dela)
class DelaAdmin(admin.ModelAdmin):
    # Делата можат да бидат менувани САМО од нивните уметници
    def has_change_permission(self, request, obj=None):
        # Супер-корисникот има пристап до сè
        if request.user.is_superuser:
            return True

        # Ако имаме конкретно дело (објект), проверуваме дали авторот е најавениот уметник
        if obj is not None:
            # Претпоставуваме дека најавениот корисник има Umetnici профил
            return hasattr(request.user, 'umetnici') and obj.avtor == request.user.umetnici

        return True  # Дозволуваме пристап до листата

    def has_delete_permission(self, request, obj=None):
        # Истата логика ја применуваме и за бришење
        if request.user.is_superuser:
            return True
        if obj is not None:
            return hasattr(request.user, 'umetnici') and obj.avtor == request.user.umetnici
        return True