from mozilla_django_oidc.auth import OIDCAuthenticationBackend


class KeycloakOIDCAuthenticationBackend(OIDCAuthenticationBackend):

    def update_user(self, user, claims):
        user = super().update_user(user, claims)
        return self._apply_roles(user, claims)

    def create_user(self, claims):
        user = super().create_user(claims)
        return self._apply_roles(user, claims)

    def _apply_roles(self, user, claims):

        print("\n🔥 CLAIMS RECEIVED:")
        print(claims)

        realm_roles = claims.get("realm_access", {}).get("roles", [])
        client_roles = (
            claims.get("resource_access", {})
            .get("django-client", {})
            .get("roles", [])
        )

        roles = set(realm_roles + client_roles)

        print("\n🔥 ALL ROLES:")
        print(roles)

        is_admin = "admin" in roles or "testadmin" in roles

        user.is_staff = is_admin
        user.is_superuser = is_admin

        user.save()

        return user