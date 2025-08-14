from flask import Blueprint, request, jsonify
from app.services.voting_service import VotingService

voting_bp = Blueprint('voting', __name__)
voting_service = VotingService()

@voting_bp.route('/vote', methods=['POST'])
def vote():
    data = request.get_json()
    response, status = voting_service.cast_vote(data)
    return jsonify(response), status

@voting_bp.route('/results', methods=['GET'])
def results():
    response, status = voting_service.get_results()
    return jsonify(response), status

@voting_bp.route('/elections', methods=['GET'])
def get_elections():
    response, status = voting_service.get_elections()
    return jsonify(response), status

@voting_bp.route('/elections/<int:election_id>/candidates', methods=['GET'])
def get_candidates_by_election(election_id):
    response, status = voting_service.get_candidates_by_election(election_id)
    return jsonify(response), status
