import json
from pathlib import Path


class MemoryService:
    def __init__(self, storage_path="memory_store.json"):
        self.path = Path(storage_path)
        if not self.path.exists():
            self.path.write_text(json.dumps({}))

    def _read(self):
        return json.loads(self.path.read_text())

    def _write(self, data):
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2))

    def get_user(self, user_id):
        data = self._read()
        return data.get(str(user_id), {})

    def set_user(self, user_id, obj):
        data = self._read()
        data[str(user_id)] = obj
        self._write(data)

    def get_user_level(self, user_id):
        return self.get_user(user_id).get("level")

    def add_weaknesses(self, user_id, weaknesses):
        user = self.get_user(user_id) or {}
        wk = set(user.get("weaknesses", []))
        wk.update(weaknesses)
        user["weaknesses"] = list(wk)
        self.set_user(user_id, user)

    def add_blockers(self, user_id, blockers):
        user = self.get_user(user_id) or {}
        block = user.get("blockers", {})
        # merge
        for k, v in blockers.items():
            block.setdefault(k, [])
            block[k] = list(set(block[k] + v))
        user["blockers"] = block
        self.set_user(user_id, user)

    def get_weaknesses(self, user_id):
        return self.get_user(user_id).get("weaknesses", [])


memory = MemoryService("memory_store.json")
