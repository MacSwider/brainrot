"""
Demo script showing off the brainrot anti-library.
Run this to see absurd but functional code in action!
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from brainrot import (
    casino,
    maybe,
    AntiFloat,
    LazyString,
    GhostValue,
    Pointer,
    SchrödingerVar,
    Seppuku,
    SeppukuList,
    SeppukuError,
    preimport,
    EncryptedModuleImporter,
)

def main():
    print("=" * 60)
    print("BRAINROT ANTI-LIBRARY DEMO")
    print("=" * 60)
    print()
    
    # Casino demo
    print("CASINO - Pseudo-switch with random elif chain")
    print("-" * 60)
    
    def case1():
        return "You got case 1!"
    
    def case2():
        return "You got case 2!"
    
    def case3():
        return "You got case 3!"
    
    def default_case():
        return "Default case"
    
    result = casino(2, {
        1: case1,
        2: case2,
        3: case3,
    }, default=default_case)
    print(f"casino(2, cases): {result}")
    print()
    
    # Maybe demo
    print("MAYBE - Capricious boolean")
    print("-" * 60)
    for i in range(5):
        try:
            result = maybe(probability_true=0.7, exception_probability=0.2)
            print(f"maybe() attempt {i+1}: {result}")
        except RuntimeError as e:
            print(f"maybe() attempt {i+1}: Exception - {e}")
    print()
    
    # AntiFloat demo
    print("ANTIFLOAT - Float stored as list of strings")
    print("-" * 60)
    af1 = AntiFloat(3.14)
    af2 = AntiFloat(2.71)
    print(f"AntiFloat(3.14): {af1}")
    print(f"Parts: {af1.parts}")
    print(f"AntiFloat(2.71): {af2}")
    print(f"Addition: {af1 + af2}")
    print(f"Multiplication: {af1 * af2}")
    print()
    
    # LazyString demo
    print("LAZYSTRING - String composed only when accessed")
    print("-" * 60)
    
    def get_name():
        return "Brainrot"
    
    def get_version():
        return "0.2.0"
    
    lazy = LazyString("Hello from ", get_name, " v", get_version, "!")
    print(f"LazyString (before evaluation): {repr(lazy)}")
    print(f"LazyString (after evaluation): {str(lazy)}")
    print(f"Length: {len(lazy)}")
    print()
    
    # GhostValue demo
    print("GHOSTVALUE - Value invisible in debugger")
    print("-" * 60)
    ghost = GhostValue(42)
    print(f"GhostValue: {ghost}")
    print(f"GhostValue.value: {ghost.value}")
    print(f"GhostValue == 42: {ghost == 42}")
    print(f"GhostValue + 8: {ghost.value + 8}")
    print()
    
    # Pointer demo
    print("POINTER - Reference to value")
    print("-" * 60)
    ptr = Pointer(100)
    print(f"Pointer initial value: {ptr.value}")
    ptr.value = 200
    print(f"Pointer after change: {ptr.value}")
    print(f"Pointer + 50: {ptr + 50}")
    print()
    
    # SchrödingerVar demo
    print("SCHROEDINGERVAR - Random value on read/compare")
    print("-" * 60)
    schro = SchrödingerVar(1, 2, 3, 4, 5)
    print(f"SchrödingerVar (before observation): {repr(schro)}")
    print(f"SchrödingerVar (first read): {schro.value}")
    print(f"SchrödingerVar (second read): {schro.value}")
    print(f"SchrödingerVar == 3: {schro == 3}")
    schro.reset()
    print(f"After reset, new observation: {schro.value}")
    print()
    
    # Seppuku demo
    print("SEPPUKU - Honorable suicide on mission failure")
    print("-" * 60)
    
    print("Seppuku wrapper with list mission:")
    my_list = [1, 2, 3]
    seppuku_obj = Seppuku(my_list)
    seppuku_obj.set_mission(lambda x: len(x) > 0)  # Mission: list must not be empty
    
    print(f"  Initial list: {seppuku_obj.value}")
    seppuku_obj.value.pop()
    print(f"  After pop: {seppuku_obj.value}")
    seppuku_obj.value.pop()
    print(f"  After pop: {seppuku_obj.value}")
    
    try:
        seppuku_obj.value.pop()  # This will trigger seppuku
        print(f"  After pop: {seppuku_obj.value}")
    except SeppukuError as e:
        print(f"  {e}")
    
    print("\nSeppukuList with mission:")
    seppuku_list = SeppukuList([1, 2, 3])
    seppuku_list.set_mission(lambda lst: len(lst) >= 2)  # Must have at least 2 items
    
    print(f"  Initial: {seppuku_list}")
    seppuku_list.pop()
    print(f"  After pop: {seppuku_list}")
    
    try:
        seppuku_list.pop()  # This will trigger seppuku
        print(f"  After pop: {seppuku_list}")
    except SeppukuError as e:
        print(f"  {e}")
    print()
    
    # Preimport demo
    print("PREIMPORT - Force module processing before import")
    print("-" * 60)
    try:
        math_module = preimport("math")
        print(f"Pre-imported math module: {math_module}")
        print(f"math.pi = {math_module.pi}")
    except Exception as e:
        print(f"Error: {e}")
    print()
    
    # EncryptedModuleImporter demo
    print("ENCRYPTED MODULE IMPORTER - Modules as encrypted JSON")
    print("-" * 60)
    importer = EncryptedModuleImporter()
    
    # Create a simple module
    module_code = '''
def hello():
    return "Hello from encrypted module!"

def add(a, b):
    return a + b
'''
    
    encrypted = importer.encrypt_module(module_code, "test_module")
    print(f"Encrypted module length: {len(encrypted)} characters")
    
    # Decrypt and load
    module = importer.load_encrypted_module(encrypted)
    print(f"Loaded module: {module}")
    print(f"module.hello(): {module.hello()}")
    print(f"module.add(5, 3): {module.add(5, 3)}")
    print()
    
    print("=" * 60)
    print("Demo complete! Your sanity may vary.")
    print("=" * 60)

if __name__ == "__main__":
    main()
