from lib.time_error import *
from unittest.mock import Mock

def test_time_error():
    request = Mock()

    response = Mock()
    response.json.return_value = {
        "unixtime": 1760526179.2966359
    }

    request.get.return_value = response

    time = Mock()
    time.time.return_value = 1760526178.2495837

    time_error = TimeError(requester=request, timer=time)
    
    assert time_error.error() == 1.0470521450042725

