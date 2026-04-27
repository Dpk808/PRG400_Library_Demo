class RecommendationService:
    def __init__(self):
        self._fiction = {
            'novels', 'fantasy', 'romance', 'mystery', 'thriller',
            'sci-fi', 'science fiction', 'comics', 'poetry', 'drama',
            'adventure', 'classics'
        }
        self._nonfiction = {
            'self-help', 'biographies', 'biography', 'history', 'science',
            'technology', 'business', 'finance', 'psychology', 'philosophy',
            'education'
        }

        self._goal_boosts = {
            'Pure entertainment & relaxation': self._fiction,
            'Learning a new skill or subject': {'technology', 'science', 'business', 'finance'},
            'Personal growth & self-improvement': {'self-help', 'psychology', 'philosophy'},
            'Exploring new cultures or perspectives': {'history', 'biographies', 'novels'},
            'Academic or professional research': {'science', 'technology', 'history'}
        }

        self._mood_boosts = {
            'Light & Fun': {'comics', 'novels', 'poetry'},
            'Deep & Thought-provoking': {'philosophy', 'psychology', 'classics', 'history'},
            'Action-packed & Fast-paced': {'thriller', 'mystery', 'adventure', 'sci-fi', 'fantasy'},
            'Emotional & Moving': {'romance', 'drama', 'poetry', 'novels'},
            'Educational & Informative': self._nonfiction
        }

    def get_suggestions(self, survey_data, books, top_n=5):
        if not books:
            return []

        scored = []
        for book in books:
            score = self._score_book(survey_data, book)
            scored.append((score, book))

        scored.sort(key=lambda item: (-item[0], item[1].title.lower()))

        chosen = []
        used_categories = set()
        for score, book in scored:
            if len(chosen) >= top_n:
                break
            category = (book.category or '').strip().lower()
            if category and category not in used_categories:
                chosen.append((score, book))
                used_categories.add(category)

        if len(chosen) < top_n:
            for score, book in scored:
                if len(chosen) >= top_n:
                    break
                if (score, book) in chosen:
                    continue
                chosen.append((score, book))

        return [self._to_suggestion(survey_data, score, book) for score, book in chosen]

    def _score_book(self, survey_data, book):
        score = 0
        category = (book.category or '').strip().lower()
        genre_type = (survey_data.get('genre_type') or '').strip()
        reading_goal = (survey_data.get('reading_goal') or '').strip()
        mood = (survey_data.get('mood') or '').strip()

        if genre_type == 'Fiction':
            if category in self._fiction:
                score += 3
            elif category in self._nonfiction:
                score -= 1
        elif genre_type == 'Non-Fiction':
            if category in self._nonfiction:
                score += 3
            elif category in self._fiction:
                score -= 1

        goal_set = self._goal_boosts.get(reading_goal, set())
        if category in goal_set:
            score += 2

        mood_set = self._mood_boosts.get(mood, set())
        if category in mood_set:
            score += 1

        if book.available_count > 0:
            score += 1

        return score

    def _to_suggestion(self, survey_data, score, book):
        confidence = 0.4 + (score * 0.08)
        confidence = max(0.4, min(0.95, confidence))

        genre_type = survey_data.get('genre_type') or 'Any'
        mood = survey_data.get('mood') or 'your mood'
        reading_goal = survey_data.get('reading_goal') or 'your goals'
        reason = (
            f"Fits your {genre_type.lower()} preference and {mood.lower()} mood. "
            f"Great for {reading_goal.lower()}."
        )

        return {
            'title': book.title,
            'author': book.author,
            'reason': reason,
            'confidence': confidence
        }
