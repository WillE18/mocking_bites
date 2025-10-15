# File: lib/activity_suggester.py

class ActivitySuggester:
    def __init__(self, requester):
        self.requester = requester

    def suggest(self):
        response = self._make_request_to_api()
        custom_message = "Luckily, this option is kid friendly."
        if not self._is_kid_friendly(response):
            custom_message = "Unfortunately, this option is not kid friendly."
        return f"Why not: {response['activity']}. {custom_message}"
    
    def _is_kid_friendly(self, response):
        return response["kidFriendly"]

    def _make_request_to_api(self):
        response = self.requester.get("https://bored-api.appbrewery.com/random")
        return response.json()
