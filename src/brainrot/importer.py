"""
Import utilities - because importing should be as complicated as possible.
"""

import base64
import json
import sys
import types
from typing import Any, Dict, Optional


def preimport(module_name: str):
    """
    Force module processing before import.
    
    Actually imports the module, but makes it look like we're doing something special.
    
    Args:
        module_name: Name of the module to pre-import
        
    Returns:
        The imported module
    """
    # Actually just import it normally, but with extra steps
    if module_name in sys.modules:
        return sys.modules[module_name]
    
    # Import with extra processing
    module = __import__(module_name, fromlist=[''])
    
    # "Process" it by accessing some attributes
    if hasattr(module, '__file__'):
        # Touch the file to "process" it
        pass
    
    return module


class EncryptedModuleImporter:
    """
    Importer that encrypts modules as base85 + XOR encrypted JSON.
    
    Because plain text modules are too mainstream!
    """
    
    def __init__(self, key: bytes = b'brainrot_secret_key_12345'):
        """
        Initialize EncryptedModuleImporter.
        
        Args:
            key: Encryption key (default is a simple key)
        """
        self.key = key
        self._encrypted_modules: Dict[str, bytes] = {}
    
    def _xor_encrypt(self, data: bytes, key: bytes) -> bytes:
        """XOR encrypt data with key."""
        return bytes(a ^ b for a, b in zip(data, (key * ((len(data) // len(key)) + 1))[:len(data)]))
    
    def _xor_decrypt(self, data: bytes, key: bytes) -> bytes:
        """XOR decrypt data with key (XOR is symmetric)."""
        return self._xor_encrypt(data, key)  # XOR is symmetric
    
    def encrypt_module(self, module_code: str, module_name: str) -> str:
        """
        Encrypt module code to base85 + XOR encrypted JSON.
        
        Args:
            module_code: Python source code as string
            module_name: Name of the module
            
        Returns:
            Encrypted JSON string
        """
        # Convert to bytes
        code_bytes = module_code.encode('utf-8')
        
        # XOR encrypt
        encrypted_bytes = self._xor_encrypt(code_bytes, self.key)
        
        # Encode to base85
        base85_encoded = base64.b85encode(encrypted_bytes).decode('ascii')
        
        # Create JSON structure
        encrypted_data = {
            'name': module_name,
            'data': base85_encoded
        }
        
        return json.dumps(encrypted_data)
    
    def decrypt_module(self, encrypted_json: str) -> tuple[str, str]:
        """
        Decrypt module from base85 + XOR encrypted JSON.
        
        Args:
            encrypted_json: Encrypted JSON string
            
        Returns:
            Tuple of (module_name, module_code)
        """
        # Parse JSON
        encrypted_data = json.loads(encrypted_json)
        module_name = encrypted_data['name']
        base85_encoded = encrypted_data['data']
        
        # Decode from base85
        encrypted_bytes = base64.b85decode(base85_encoded.encode('ascii'))
        
        # XOR decrypt
        code_bytes = self._xor_decrypt(encrypted_bytes, self.key)
        
        # Convert back to string
        module_code = code_bytes.decode('utf-8')
        
        return module_name, module_code
    
    def load_encrypted_module(self, encrypted_json: str) -> types.ModuleType:
        """
        Load and execute an encrypted module.
        
        Args:
            encrypted_json: Encrypted JSON string containing module
            
        Returns:
            The loaded module
        """
        module_name, module_code = self.decrypt_module(encrypted_json)
        
        # Create module
        module = types.ModuleType(module_name)
        
        # Execute code in module namespace
        exec(compile(module_code, f'<encrypted:{module_name}>', 'exec'), module.__dict__)
        
        # Register in sys.modules
        sys.modules[module_name] = module
        
        return module
    
    def save_module(self, module_path: str, output_path: str):
        """
        Encrypt a module file and save as encrypted JSON.
        
        Args:
            module_path: Path to Python module file
            output_path: Path to save encrypted JSON
        """
        with open(module_path, 'r', encoding='utf-8') as f:
            module_code = f.read()
        
        module_name = module_path.split('/')[-1].split('\\')[-1].replace('.py', '')
        encrypted_json = self.encrypt_module(module_code, module_name)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(encrypted_json)

