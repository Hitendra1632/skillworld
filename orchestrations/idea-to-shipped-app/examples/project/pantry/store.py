import json, os
from datetime import date

class Store:
    """JSON-file pantry. Interface: add(name, expiry), list()."""
    def __init__(self, path):
        self.path = path

    def _load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path) as f:
            return json.load(f)

    def add(self, name, expiry):
        name = name.strip()
        if not name:
            raise ValueError("name required")
        items = self._load()
        items.append({"name": name, "expiry": expiry.isoformat()})
        with open(self.path, "w") as f:
            json.dump(items, f)

    def list(self):
        return sorted(self._load(), key=lambda i: i["expiry"])

    def expiring(self, days, today=None):
        from datetime import timedelta
        today = today or date.today()
        limit = (today + timedelta(days=days)).isoformat()
        return [i for i in self.list() if i["expiry"] <= limit]
