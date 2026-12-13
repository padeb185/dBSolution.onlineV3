from django.test import TestCase

# Create your tests here.


from django.test import SimpleTestCase
from django.urls import resolve, reverse


class AdministrateurTenantTests(SimpleTestCase):
    """Ajout d'un administrateur de tenant depuis le tableau de bord admin."""

    def test_role_administrateur_est_un_role_valide(self):
        from .models import Utilisateur
        from .views_tenants import ROLE_ADMIN_TENANT
        self.assertIn(ROLE_ADMIN_TENANT, dict(Utilisateur.ROLE_CHOICES))

    def test_urls(self):
        url = reverse("utilisateurs:tenant_admin_choisir")
        self.assertEqual(resolve(url).url_name, "tenant_admin_choisir")
        url = reverse("utilisateurs:tenant_utilisateur_admin",
                      args=[1, "6f1c2b9e-0000-4000-8000-000000000001"])
        self.assertTrue(url.endswith("/administrateur/"))


class BlocageUtilisateurTests(SimpleTestCase):
    """Blocage / déblocage d'un utilisateur par la direction ou un administrateur."""

    def _u(self, role="mecanicien", societe_id=1, superuser=False, bloque=False):
        import uuid
        from .models import Utilisateur
        u = Utilisateur(id=uuid.uuid4(), role=role, is_superuser=superuser, is_active=True, bloque=bloque,
                        email=f"{uuid.uuid4().hex[:8]}@exemple.be")
        u.societe_id = societe_id
        return u

    def test_droits(self):
        from .blocage import refus_blocage
        direction = self._u("direction")
        admin = self._u("direction", societe_id=None, superuser=True)
        self.assertIsNone(refus_blocage(direction, self._u()))
        self.assertIsNotNone(refus_blocage(direction, direction))                  # soi-même
        self.assertIsNotNone(refus_blocage(direction, self._u(societe_id=2)))     # autre société
        self.assertIsNotNone(refus_blocage(direction, self._u(superuser=True)))   # administrateur
        self.assertIsNotNone(refus_blocage(self._u("mecanicien"), self._u()))     # pas la direction
        self.assertIsNone(refus_blocage(admin, self._u(societe_id=2)))
        self.assertIsNone(refus_blocage(admin, self._u(superuser=True)))
        self.assertIsNotNone(refus_blocage(admin, admin))

    def test_compte_bloque_refuse_par_le_backend(self):
        from .backends import PublicSchemaModelBackend
        b = PublicSchemaModelBackend()
        self.assertTrue(b.user_can_authenticate(self._u()))
        self.assertFalse(b.user_can_authenticate(self._u(bloque=True)))

    def test_url(self):
        url = reverse("utilisateurs:utilisateur_blocage", args=["6f1c2b9e-0000-4000-8000-000000000001"])
        self.assertEqual(resolve(url).url_name, "utilisateur_blocage")

    def test_gabarits(self):
        from django.template.loader import get_template
        for t in ("utilisateurs/_bouton_blocage.html", "utilisateurs/_badge_blocage.html",
                  "utilisateurs/liste_utilisateurs.html", "utilisateurs/tenants/tenant_detail.html"):
            get_template(t)
