from flask import Blueprint, request, jsonify
from app.services.admin_service import AdminService

admin_bp = Blueprint('admin', __name__)
admin_service = AdminService()

@admin_bp.route('/elections', methods=['POST'])
def create_election():
    data = request.get_json()
    response, status = admin_service.create_election(data)
    return jsonify(response), status

@admin_bp.route('/elections', methods=['GET'])
def get_elections():
    response, status = admin_service.get_elections()
    return jsonify(response), status

@admin_bp.route('/voters/approve', methods=['POST'])
def approve_voter():
    data = request.get_json()
    response, status = admin_service.approve_voter(data)
    return jsonify(response), status

@admin_bp.route('/voters/unapproved', methods=['GET'])
def get_unapproved_voters():
    response, status = admin_service.get_unapproved_voters()
    return jsonify(response), status
