from lib.cat_facts import *
from unittest.mock import Mock

def test_get_cat_fact():
    requester = Mock()
    response = Mock()
    requester.get.return_value = response
    response.json.return_value = {
        'fact': 'Cat bites are more likely to become infected than dog bites.',
        'length': 60
    }

    cat_facter = CatFacts(requester)
    assert cat_facter.provide() == "Cat fact: Cat bites are more likely to become infected than dog bites."