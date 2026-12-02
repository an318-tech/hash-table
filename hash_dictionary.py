from hash_function import string_hash

class HashDictionary:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _index(self, key):
        return string_hash(key) % self.size

    def add(self, key):
        """Добавляет элемент: ключ -> хеш-значение ключа."""
        index = self._index(key)
        for i, (k, _) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, string_hash(key))
                return
        self.table[index].append((key, string_hash(key)))

    def get(self, key):
        """Поиск значения (хеша) по ключу."""
        index = self._index(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None


d = HashDictionary(10)
for word in ["cat", "dog", "bird", "code", "hash"]:
    d.add(word)

print(d.get("cat"))
print(d.get("dog"))
print(d.get("hash"))
print(d.get("fish"))
