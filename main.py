from hash_table import HashTable
from hash_function import string_hash
from hash_dictionary import HashDictionary

print("=" * 55)
print("ТЕСТ 1-2. HashTable: 10 элементов в таблице размера 5")
print("=" * 55)
ht = HashTable(5)
for i in range(10):
    ht.insert(f"key{i}", i * 10)
    print(f"  insert('key{i}', {i*10})  |  размер: {ht.size}, элементов: {ht.count}")

print("\nПроверка поиска:")
for i in range(10):
    print(f"  search('key{i}') = {ht.search(f'key{i}')}")

print("\nresize сработал при заполнении >70%:", ht.size == 20)
print("Все 10 значений найдены:", all(ht.search(f"key{i}") == i * 10 for i in range(10)))

print("\n" + "=" * 55)
print("Удаление элементов")
print("=" * 55)
print("delete('key3')  =", ht.delete("key3"))
print("search('key3')  =", ht.search("key3"))
print("delete('key3') повторно =", ht.delete("key3"))

print("\n" + "=" * 55)
print("ТЕСТ 3. string_hash (сумма ASCII-кодов)")
print("=" * 55)
print("  string_hash('abc')  =", string_hash("abc"), "(97+98+99)")
print("  string_hash('cat')  =", string_hash("cat"))
print("  string_hash('')     =", string_hash(""))

print("\n" + "=" * 55)
print("ТЕСТ 4. HashDictionary: ключ -> хеш-значение")
print("=" * 55)
d = HashDictionary(10)
for word in ["cat", "dog", "bird", "code", "hash"]:
    d.add(word)

for word in ["cat", "dog", "bird", "code", "hash", "fish"]:
    print(f"  get('{word}') = {d.get(word)}")
