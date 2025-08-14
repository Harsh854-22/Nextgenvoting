from app.database import supabase_client
import bcrypt
import jwt
from flask import current_app

class AuthService:
    def register_voter(self, data):
        try:
            hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
            res = supabase_client.table('voters').insert({
                'full_name': data['full_name'],
                'email': data['email'],
                'password': hashed_password.decode('utf-8'),
                'aadhaar_number': data['aadhaar_number'],
                'is_verified': False,
                'role': 'voter'
            }).execute()
            return {'message': 'Voter registered successfully, pending approval'}, 201
        except Exception as e:
            return {'error': str(e)}, 400

    def login_voter(self, data):
        try:
            res = supabase_client.table('voters').select('*').eq('email', data['email']).execute()
            if res.data:
                voter = res.data[0]
                if bcrypt.checkpw(data['password'].encode('utf-8'), voter['password'].encode('utf-8')):
                    if voter['is_verified']:
                        token = jwt.encode({'user_id': voter['id'], 'role': voter['role']}, current_app.config['SECRET_KEY'], algorithm='HS256')
                        return {'token': token}, 200
                    else:
                        return {'error': 'Voter not verified'}, 401
                else:
                    return {'error': 'Invalid credentials'}, 401
            else:
                return {'error': 'Invalid credentials'}, 401
        except Exception as e:
            return {'error': str(e)}, 400

    def verify_otp(self, data):
        # This is a placeholder for OTP verification logic
        return {'message': 'OTP verified successfully'}, 200
