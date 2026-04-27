import json

from models import db, SurveyResponse


class SurveyService:
    REQUIRED_FIELDS = [
        'genre_type',
        'frequency',
        'mood',
        'length',
        'series_pref',
        'age_group',
        'reading_goal'
    ]

    def parse_form(self, form):
        payload = {}
        for key in self.REQUIRED_FIELDS:
            val = form.get(key)
            if not val:
                return None, 'Please complete all required survey fields.'
            payload[key] = val

        payload['fiction_genres'] = form.getlist('fiction_genres')
        payload['nonfiction_genres'] = form.getlist('nonfiction_genres')
        payload['avoid_topics'] = form.getlist('avoid_topics')

        payload['last_books'] = [
            form.get('last_book_1') or '',
            form.get('last_book_2') or '',
            form.get('last_book_3') or ''
        ]
        if form.get('skip_last_three'):
            payload['last_books'] = []

        payload['favorite_author'] = form.get('favorite_author') or ''
        payload['additional_preferences'] = form.get('additional_preferences') or ''

        return payload, None

    def save_response(self, user_id, payload):
        survey_json = json.dumps(payload)
        record = SurveyResponse(user_id=user_id, data=survey_json)
        try:
            db.session.add(record)
            db.session.commit()
            return record
        except Exception:
            db.session.rollback()
            raise

    def get_latest_survey(self, user_id):
        return SurveyResponse.query.filter_by(user_id=user_id).order_by(
            SurveyResponse.created_at.desc()
        ).first()

    def parse_survey_data(self, data):
        try:
            return json.loads(data), None
        except Exception:
            return None, 'Invalid survey data.'
