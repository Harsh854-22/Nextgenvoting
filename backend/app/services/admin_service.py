from app.database import supabase_client

class AdminService:
    def create_election(self, data):
        try:
            res = supabase_client.table('elections').insert({
                'name': data['name'],
                'start_date': data['start_date'],
                'end_date': data['end_date']
            }).execute()
            return {'message': 'Election created successfully'}, 201
        except Exception as e:
            return {'error': str(e)}, 400

    def get_elections(self):
        try:
            res = supabase_client.table('elections').select('*').execute()
            return res.data, 200
        except Exception as e:
            return {'error': str(e)}, 400

    def approve_voter(self, data):
        try:
            res = supabase_client.table('voters').update({'is_verified': True}).eq('id', data['voter_id']).execute()
            return {'message': 'Voter approved successfully'}, 200
        except Exception as e:
            return {'error': str(e)}, 400

    def get_unapproved_voters(self):
        try:
            res = supabase_client.table('voters').select('*').eq('is_verified', False).execute()
            return res.data, 200
        except Exception as e:
            return {'error': str(e)}, 400
