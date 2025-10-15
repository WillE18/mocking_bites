class TimeError:
    def __init__(self, requester, timer):
        self._requester = requester
        self._timer = timer
    def error(self):
        return self._get_server_time() - self._timer.time()
    def _get_server_time(self):
        response = self._requester.get("https://worldtimeapi.org/api/ip")
        json = response.json()
        return json["unixtime"]