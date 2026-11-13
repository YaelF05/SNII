import jwt
from jwt import InvalidTokenError

def verifyJsonWebToken(token):
    '''
    Decode the JSON web token passed and return it.
    '''
    try:
        # You need to provide the secret key used to encode the token
        # Replace 'your_secret_key' with the actual secret key
        decoded_token = jwt.decode(token, 'your_secret_key', algorithms=['HS256'])
        return decoded_token
    except InvalidTokenError:
        return None