class HashTable:
    def __init__(self, size):
    #Initialize the hash table with a fixed size.
        self.size = size
        # Each bucket is an empty list to support chaining
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
    #Compute the hash index for a given key.
        return hash(key) % self.size

    def insert(self, key, value):
    #Insert or update a key-value pair in the hash table.
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = [key_value]
        else:
            # Check if key already exists in the bucket
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value  # Update existing value
                    return True
            # If key not found, append new key-value pair
            self.table[key_hash].append(key_value)
        return True

    def get(self, key):
    #Retrieve the value associated with a given key.
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]
        if bucket is not None:
            for pair in bucket:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
    #Remove a key-value pair from the hash table.
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        if bucket is not None:
            for i, pair in enumerate(bucket):
                if pair[0] == key:
                    del bucket[i]  # Remove only the matching pair
                    print(f"The pair {pair} has been deleted from the table")
                    return True  
        return False  # Key not found


# Test the hash table
H = HashTable(5)
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)
H.delete("apple")

print(H.get("apple"))   # Expected: None
print(H.get("orange"))  # Expected: 20
print(H.get("banana"))  # Expected: 30
