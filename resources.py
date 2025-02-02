from flask import Blueprint, request
from flask_restful import Resource, Api
from models import FAQ, db

# Create a Blueprint for the API
api_bp = Blueprint('api', __name__)
api = Api(api_bp)

class FAQResource(Resource):
    def get(self):
        lang = request.args.get('lang', 'en')
        faqs = FAQ.query.all()
        result = []
        for faq in faqs:
            question = faq.get_translated_question(lang)
            result.append({'id': faq.id, 'question': question, 'answer': faq.answer})
        return result

# Add the FAQResource to the API
api.add_resource(FAQResource, '/faqs')