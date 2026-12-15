# theme/views.py (ou core/views.py)
from django.shortcuts import render, redirect

def home_view(request):
    if request.user.is_authenticated:
        return redirect("utilisateurs:dashboard")
    # Si l'utilisateur n'est pas connecté, afficher la page home
    return render(request, "home.html")


def confidentialite_app_view(request):
    """Politique de confidentialité de l'application CarsCosts (page publique, liée depuis l'application)."""
    from django.shortcuts import render as _render
    fournisseur = None
    try:
        from licence.models import ContratFourniture
        fournisseur = ContratFourniture.en_vigueur()
    except Exception:       # schéma sans table (tenant) ou base indisponible : page sans coordonnées
        fournisseur = None
    return _render(request, "theme/confidentialite_app.html", {"f": fournisseur})
