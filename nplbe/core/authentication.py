from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from jose import jwt
import requests

KEYCLOAK_SERVER = "http://localhost:8080"
REALM = "k-npl"
CLIENT_ID = "angular-app"

class KeycloakAuthentication(BaseAuthentication):

    def get_keycloak_public_keys(self):
        url = f"{KEYCLOAK_SERVER}/realms/{REALM}/protocol/openid-connect/certs"
        return requests.get(url).json()

    def authenticate(self, request):

        auth = request.headers.get("Authorization")

        if not auth:
            return None

        if not auth.startswith("Bearer "):
            raise AuthenticationFailed("Invalid auth header")

        token = auth.split(" ")[1]

        try:
            jwks = self.get_keycloak_public_keys()

            header = jwt.get_unverified_header(token)

            key = next(
                k for k in jwks["keys"]
                if k["kid"] == header["kid"]
            )

            payload = jwt.decode(
                token,
                key,
                algorithms=["RS256"],
                audience="account",
                issuer=f"{KEYCLOAK_SERVER}/realms/{REALM}",
            )

            user = type("User", (), {
                "is_authenticated": True,
                "username": payload.get("preferred_username"),
                "email": payload.get("email"),
            })()

            return (user, token)

        except Exception as e:
            raise AuthenticationFailed(str(e))