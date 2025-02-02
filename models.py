from extensions import db
from googletrans import Translator

class FAQ(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)
    question_hi = db.Column(db.Text)
    question_bn = db.Column(db.Text)

    def get_translated_question(self, lang='en'):
        if lang == 'hi':
            return self.question_hi or self.question
        elif lang == 'bn':
            return self.question_bn or self.question
        return self.question

    @staticmethod
    def translate_text(text, dest_lang):
        translator = Translator()
        translation = translator.translate(text, dest=dest_lang)
        return translation.text