class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.count = 0
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, _) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))
        self.count += 1
        if self.count / self.size > 0.7:
            self.resize()

    def search(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        for i, (k, _) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                self.count -= 1
                return True
        return False

    def resize(self):
        old_table = self.table
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        for bucket in old_table:
            for key, value in bucket:
                index = self._hash(key)
                self.table[index].append((key, value))

ht = HashTable(5)
for i in range(10):
    ht.insert(f"key{i}", i * 10)

for i in range(10):
    print(f"key{i} ->", ht.search(f"key{i}"))

print("Размер таблицы после вставок:", ht.size)
print("Удаляем key3:", ht.delete("key3"))
print("Поиск key3 после удаления:", ht.search("key3"))

