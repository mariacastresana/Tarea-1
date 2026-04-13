from collections import deque

"""
Maria Castresana A01722702

Me apoyé en Claude para tener una base del código, pero fui revisando
cada parte para entender cómo funcionaba y asegurarme de que hacía lo que se pedía.

Test Cases:

Para el Stack probé que al hacer push de varios números, el pop los regresara
al revés. También verifiqué que peek no borrara nada, que size diera el
número correcto, y que intentar hacer pop en un stack vacío lanzara un error.
Como prueba práctica hice una función que revisa si los paréntesis de una
expresión están balanceados.

Para la Queue queuee varios tokens como int, x, =, 5 y cheque que
salieran en el mismo orden en que entraron. También probé que dequeue
en una cola vacía lanzara un error y que size se actualizara bien.

Para la Hash Table probé insertar claves, obtener sus valores, y actualizar
una clave que ya existía para ver que no se duplicara. También verifiqué que
buscar una clave que no existe regrese un valor por default, que contains funcione bien, 
y que delete quite la clave correctamente. Intentar
borrar algo que no existe lanza un error.
"""

# ── STACK (LIFO) ──────────────────────────────────────────
class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack vacío")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack vacío")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack(top→{self._data[::-1]})"


# ── QUEUE (FIFO) ──────────────────────────────────────────
class Queue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue vacía")
        return self._data.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("Queue vacía")
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Queue({list(self._data)})"


# ── HASH TABLE ────────────────────────────────────────────
class HashTable:
    def __init__(self):
        self._data = {}

    def put(self, key, value):
        self._data[key] = value

    def get(self, key, default=None):
        return self._data.get(key, default)

    def delete(self, key):
        if key not in self._data:
            raise KeyError(f"'{key}' no existe")
        del self._data[key]

    def contains(self, key):
        return key in self._data

    def keys(self):
        return list(self._data.keys())

    def values(self):
        return list(self._data.values())

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"HashTable({self._data})"


# ── DEMO / TEST CASES ─────────────────────────────────────
if __name__ == "__main__":

    print("=== STACK ===")
    s = Stack()
    s.push(10); s.push(20); s.push(30)
    print(s)                        # Stack(top→[30, 20, 10])
    print("peek:", s.peek())        # 30
    print("pop:", s.pop())          # 30
    print("size:", s.size())        # 2
    try:
        Stack().pop()               # excepción controlada
    except IndexError as e:
        print("Error esperado:", e)

    # Aplicación: balanceo de paréntesis
    def balanced(expr):
        s, pairs = Stack(), {')':'(', ']':'[', '}':'{'}
        for ch in expr:
            if ch in '([{': s.push(ch)
            elif ch in ')]}':
                if s.is_empty() or s.pop() != pairs[ch]: return False
        return s.is_empty()

    print("'(a+[b])'  balanceada:", balanced("(a+[b])"))   # True
    print("'((x+y)'   balanceada:", balanced("((x+y)"))    # False

    print("\n=== QUEUE ===")
    q = Queue()
    q.enqueue("int"); q.enqueue("x"); q.enqueue("="); q.enqueue("5")
    print(q)                        # Queue(['int', 'x', '=', '5'])
    print("front:", q.front())      # int
    print("dequeue:", q.dequeue())  # int
    print("size:", q.size())        # 3
    try:
        Queue().dequeue()
    except IndexError as e:
        print("Error esperado:", e)

    print("\n=== HASH TABLE ===")
    ht = HashTable()
    ht.put("x", 10); ht.put("y", 20); ht.put("nombre", "Ana")
    print(ht)
    print("get x:", ht.get("x"))            # 10
    ht.put("x", 99)                         # actualizar
    print("get x (actualizado):", ht.get("x"))  # 99
    print("contains 'y':", ht.contains("y"))    # True
    ht.delete("y")
    print("después de delete 'y':", ht.keys())  # ['x', 'nombre']
    print("get default:", ht.get("z", "N/A"))   # N/A
    try:
        ht.delete("noExiste")
    except KeyError as e:
        print("Error esperado:", e)

