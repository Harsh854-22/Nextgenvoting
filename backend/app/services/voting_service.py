from app.database import supabase_client

class VotingService:
    def cast_vote(self, data):
        try:
            # Check if voter has already voted
            res = supabase_client.table('votes').select('*').eq('voter_id', data['voter_id']).eq('election_id', data['election_id']).execute()
            if res.data:
                return {'error': 'Voter has already voted in this election'}, 400

            res = supabase_client.table('votes').insert({
                'voter_id': data['voter_id'],
                'election_id': data['election_id'],
                'candidate_id': data['candidate_id']
            }).execute()
            
            # Mark voter as voted
            supabase_client.table('voters').update({'has_voted': True}).eq('id', data['voter_id']).execute()

            return {'message': 'Vote cast successfully'}, 201
        except Exception as e:
            return {'error': str(e)}, 400

    def get_results(self):
        try:
            res = supabase_client.rpc('get_election_results', {}).execute()
            return res.data, 200
        except Exception as e:
            return {'error': str(e)}, 400

    def get_elections(self):
        try:
            res = supabase_client.table('elections').select('*').eq('is_active', True).execute()
            return res.data, 200
        except Exception as e:
            return {'error': str(e)}, 400

    def get_candidates_by_election(self, election_id):
        try:
            res = supabase_client.table('candidates').select('*').eq('election_id', election_id).execute()
            return res.data, 200
        except Exception as e:
            return {'error': str(e)}, 400
