from unittest.mock import Mock
from lib.activity_suggester import ActivitySuggester

def test_get_suggested_activity_mock_api_call_kid_friendly():
    request = Mock()
    response = Mock()
    request.get.return_value = response
    response.json.return_value = {
        'activity': 'Configure two-factor authentication on your accounts',
        'kidFriendly': True,
    }
    suggester = ActivitySuggester(request)
    assert suggester.suggest() == "Why not: Configure two-factor authentication on your accounts. Luckily, this option is kid friendly."

def test_get_suggested_activity_mock_api_call_not_kid_friendly():
    request = Mock()
    response = Mock()
    request.get.return_value = response
    response.json.return_value = {
        'activity': 'Go for a drink down the pub',
        'kidFriendly': False,
    }
    suggester = ActivitySuggester(request)
    assert suggester.suggest() == "Why not: Go for a drink down the pub. Unfortunately, this option is not kid friendly."