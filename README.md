# 🧠💀 brainrot

> **A functional anti-library for when you want to make other programmers question their life choices, but still need your code to work.**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## ⚠️ WARNING ⚠️

**This library is intentionally absurd.** Every function works correctly, but uses the most inefficient, convoluted, or hilarious method possible. Use at your own risk (and sanity).

Perfect for:
- 🎭 Code reviews that need more chaos
- 😂 Making your colleagues laugh (or cry)
- 🧪 Testing if your code reviewers actually read your code
- 🎓 Teaching what NOT to do (while still being functional)
- 🎪 April Fools' Day pranks

## 📦 Installation

```bash
pip install brainrot
```

Or if you're feeling adventurous:

```bash
pip install git+https://github.com/MacSwider/brainrot.git
```

## 🎪 Features

### Core Functions

- **`casino(value, cases, default=None)`** - Pseudo-switch acting like a random chain of elif. Instead of matching directly, it randomly checks cases until one matches. Because deterministic control flow is boring!
- **`maybe(probability_true=0.5, exception_probability=0.1)`** - Bool according to whim. Sometimes True, sometimes False, sometimes raises an exception. Because why should booleans be predictable?

### Absurd Types

- **`AntiFloat(value)`** - Float stored as a list of strings. Because storing numbers as numbers is too easy!
- **`LazyString(*sources)`** - String composed only when accessed, from functions or fragments. Because evaluating strings immediately is too eager!
- **`GhostValue(value)`** - Value invisible in debugger but working logically. Uses attribute tricks to hide from inspection.
- **`Pointer(target)`** - Regular pointer (reference to value). Because Python doesn't have pointers, but we can pretend!
- **`SchrödingerVar(*possible_values)`** - Variable randomly choosing value only when read or compared. Like Schrödinger's cat - the value is both all values and none until observed!
- **`Seppuku(target, mission=None)`** - Object wrapper that commits honorable suicide if it fails its mission/oath. Once seppuku is committed, any access raises `SeppukuError`.
- **`SeppukuList(iterable, mission=None)`** - List that commits seppuku if it fails its mission. Perfect for lists with honor!

### Import Utilities

- **`preimport(module_name)`** - Force module processing before import. Actually just imports normally, but with extra steps!
- **`EncryptedModuleImporter`** - Importer that encrypts modules as base85 + XOR encrypted JSON. Because plain text modules are too mainstream!

## 🚀 Usage Examples

### Casino - Random Switch Statement

```python
from brainrot import casino

result = casino(2, {
    1: lambda: "You got case 1!",
    2: lambda: "You got case 2!",
    3: lambda: "You got case 3!",
}, default=lambda: "Default case")

print(result)  # "You got case 2!" (but checked randomly)
```

### Maybe - Capricious Boolean

```python
from brainrot import maybe

try:
    result = maybe(probability_true=0.7, exception_probability=0.2)
    print(f"Got: {result}")  # True or False (or exception!)
except RuntimeError:
    print("maybe() decided to raise an exception!")
```

### AntiFloat - Float as List of Strings

```python
from brainrot import AntiFloat

af1 = AntiFloat(3.14)
af2 = AntiFloat(2.71)

print(af1.parts)  # ['3', '.', '1', '4']
print(af1 + af2)  # AntiFloat(5.85)
print(float(af1 * af2))  # 8.5094
```

### LazyString - String Composed on Access

```python
from brainrot import LazyString

def get_name():
    return "Brainrot"

def get_version():
    return "0.2.0"

lazy = LazyString("Hello from ", get_name, " v", get_version, "!")
print(lazy)  # "Hello from Brainrot v0.2.0!" (evaluated now)
```

### GhostValue - Invisible in Debugger

```python
from brainrot import GhostValue

ghost = GhostValue(42)
print(ghost.value)  # 42
print(ghost == 42)  # True
# But try inspecting it in a debugger - the value is hidden!
```

### Pointer - Reference to Value

```python
from brainrot import Pointer

ptr = Pointer(100)
print(ptr.value)  # 100

ptr.value = 200
print(ptr.value)  # 200
print(ptr + 50)   # 250
```

### SchrödingerVar - Random Value on Observation

```python
from brainrot import SchrödingerVar

schro = SchrödingerVar(1, 2, 3, 4, 5)
print(schro.value)  # Random: 3
print(schro.value)  # Random: 1 (different!)
print(schro == 2)   # Random: True or False

schro.reset()  # Clear observation
print(schro.value)  # Random again: 4
```

### Seppuku - Honorable Suicide on Mission Failure

```python
from brainrot import Seppuku, SeppukuList, SeppukuError

# Seppuku wrapper
my_list = [1, 2, 3]
seppuku_obj = Seppuku(my_list)
seppuku_obj.set_mission(lambda x: len(x) > 0)  # Mission: list must not be empty

seppuku_obj.value.pop()  # OK
seppuku_obj.value.pop()  # OK
seppuku_obj.value.pop()  # Mission failed! Commits seppuku

try:
    print(seppuku_obj.value)  # Raises SeppukuError
except SeppukuError as e:
    print(e)  # "The object committed seppuku"

# SeppukuList
seppuku_list = SeppukuList([1, 2, 3])
seppuku_list.set_mission(lambda lst: len(lst) >= 2)  # Must have at least 2 items

seppuku_list.pop()  # OK
seppuku_list.pop()  # Mission failed! Commits seppuku
```

### Encrypted Module Importer

```python
from brainrot import EncryptedModuleImporter

importer = EncryptedModuleImporter()

# Encrypt a module
module_code = '''
def hello():
    return "Hello from encrypted module!"
'''
encrypted = importer.encrypt_module(module_code, "test_module")

# Load and use
module = importer.load_encrypted_module(encrypted)
print(module.hello())  # "Hello from encrypted module!"
```

## 🤔 Why Does This Exist?

Because sometimes you need to:
- Make code reviews more entertaining
- Demonstrate what NOT to do (while still being functional)
- Confuse your future self
- Have a laugh at absurd but working code
- Test if your teammates actually read your code

## ⚡ Performance

**Don't use this in production.** Seriously. Every function is intentionally inefficient or absurd. This is for entertainment and educational purposes only.

## 🤝 Contributing

Want to add more absurd but functional utilities? Pull requests are welcome! Just remember:
- ✅ Must be functional (actually works)
- ✅ Must be absurd (makes people go "wtf?")
- ✅ Must be hilarious (or at least mildly amusing)
- ❌ No actual bugs (intentional inefficiency is fine, broken code is not)

## 📝 License

MIT License - because even absurd code should be free.

## 🙏 Acknowledgments

Inspired by:
- All the "worst sorting algorithms" videos
- The concept of "code that works but shouldn't"
- The eternal struggle between "it works" and "it's good code"
- Quantum mechanics (Schrödinger's cat)

## ⚠️ Disclaimer

**This library is a joke.** Use it responsibly. Don't blame us if:
- Your code reviewer has a stroke
- Your production server catches fire
- Your cat runs away
- You question your career choices

**Use at your own risk. No warranties. No refunds. No sanity.**

---

Made with 💀 and 🧠 by people who have too much time on their hands.
