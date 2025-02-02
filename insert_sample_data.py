# insert_sample_data.py

from app import create_app
from extensions import db
from models import FAQ

app = create_app()

with app.app_context():
    # Create sample FAQs
    faq1 = FAQ(
        question="What is Flask?",
        answer="Flask is a micro web framework for Python.",
        question_hi="Flask क्या है?",
        question_bn="Flask কি?"
    )
    faq2 = FAQ(
        question="How to run a Flask app?",
        answer="Use the 'flask run' command.",
        question_hi="Flask ऐप कैसे चलाएं?",
        question_bn="Flask অ্যাপ কীভাবে চালাবেন?"
    )

    # Add FAQs to the session
    db.session.add(faq1)
    db.session.add(faq2)

    # Commit the session to the database
    db.session.commit()

    print("Sample data inserted successfully.")