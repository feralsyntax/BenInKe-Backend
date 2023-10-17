import jwt
from django.http import JsonResponse
from datetime import datetime

def custom_token_validation_middleware(get_response):
    def middleware(request):
        authorization_header = request.META.get('HTTP_AUTHORIZATION')
        
        if not authorization_header:
            return JsonResponse({'error': 'No token provided'}, status=401)

        token = authorization_header.split()[-1]

        try:
            # Decode the token to extract its claims (no signature verification)
            token_data = jwt.decode(token, options={'verify_signature': False})

            # Check if the token has an 'exp' (expiration) claim
            if 'exp' in token_data:
                expiration_time = token_data['exp']
                current_time = int(datetime.utcnow().timestamp())

                if current_time > expiration_time:
                    return JsonResponse({'error': 'Token has expired'}, status=401)
            
            # Additional custom validation logic can be added here

            request.access_token = token  # Store the token in the request for further processing

        except jwt.DecodeError:
            return JsonResponse({'error': 'Invalid token'}, status=401)

        return get_response(request)

    return middleware
