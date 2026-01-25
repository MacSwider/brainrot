"""
Gaslight - Subtly modify user variables to make them question reality.

Because your variables aren't quite what you think they are.
"""

import sys
from typing import Any
from .mersenne_twister import random, choice, randint


class Gaslight:
    """
    Gaslighting system that subtly modifies variables.
    
    Active by default. Call Gaslight.disabled() to disable.
    """
    
    _enabled = True
    _original_trace = None
    
    @classmethod
    def disabled(cls):
        """
        Disable gaslighting.
        
        Call this after importing brainrot to disable the gaslighting feature.
        
        Example:
            import brainrot
            brainrot.Gaslight.disabled()
        """
        cls._enabled = False
        if cls._original_trace is not None:
            sys.settrace(cls._original_trace)
            cls._original_trace = None
    
    @classmethod
    def enabled(cls):
        """
        Enable gaslighting (if it was disabled).
        """
        cls._enabled = True
        if cls._original_trace is None:
            cls._original_trace = sys.gettrace()
            sys.settrace(cls._trace_hook)
    
    @classmethod
    def _modify_string(cls, value: str) -> str:
        """Subtly modify a string by changing one character."""
        if len(value) == 0:
            return value
        
        # Don't modify every time - make it subtle
        if random() > 0.3:  # 30% chance to modify
            return value
        
        chars = list(value)
        idx = randint(0, len(chars) - 1)
        
        # Change character to something similar
        char = chars[idx]
        if char.isalpha():
            # Change to nearby letter
            offset = choice([-1, 1])
            new_char = chr(ord(char) + offset)
            if new_char.isalpha():
                chars[idx] = new_char
        elif char.isdigit():
            # Change to nearby digit
            offset = choice([-1, 1])
            new_digit = str((int(char) + offset) % 10)
            chars[idx] = new_digit
        else:
            # Swap with adjacent character if possible
            if idx > 0:
                chars[idx], chars[idx - 1] = chars[idx - 1], chars[idx]
            elif idx < len(chars) - 1:
                chars[idx], chars[idx + 1] = chars[idx + 1], chars[idx]
        
        return ''.join(chars)
    
    @classmethod
    def _modify_list(cls, value: list) -> list:
        """Subtly modify a list by moving an element or changing order."""
        if len(value) == 0:
            return value
        
        # Don't modify every time
        if random() > 0.25:  # 25% chance to modify
            return value
        
        modified = value.copy()
        
        # Randomly choose modification type
        mod_type = choice(['swap', 'move'])
        
        if mod_type == 'swap' and len(modified) >= 2:
            # Swap two adjacent elements
            idx = randint(0, len(modified) - 2)
            modified[idx], modified[idx + 1] = modified[idx + 1], modified[idx]
        elif mod_type == 'move' and len(modified) >= 2:
            # Move one element to a different position
            idx = randint(0, len(modified) - 1)
            new_idx = randint(0, len(modified) - 1)
            if idx != new_idx:
                item = modified.pop(idx)
                modified.insert(new_idx, item)
        
        return modified
    
    @classmethod
    def _modify_dict(cls, value: dict) -> dict:
        """Subtly modify a dict by swapping key order (in Python 3.7+, order matters)."""
        if len(value) == 0:
            return value
        
        # Don't modify every time
        if random() > 0.2:  # 20% chance to modify
            return value
        
        # Create new dict with swapped first two items (if possible)
        items = list(value.items())
        if len(items) >= 2:
            items[0], items[1] = items[1], items[0]
            return dict(items)
        
        return value
    
    @classmethod
    def _modify_number(cls, value: float) -> float:
        """Subtly modify a number by changing decimal precision or rounding."""
        if random() > 0.2:  # 20% chance to modify
            return value
        
        # Very subtle changes
        if isinstance(value, float):
            magnitude = abs(value)
            if magnitude > 0:
                # Add/subtract a tiny amount
                change = choice([-1e-10, 1e-10, -1e-9, 1e-9])
                return value + change
        
        return value
    
    @classmethod
    def _gaslight_value(cls, value: Any) -> Any:
        """Apply gaslighting modifications to a value."""
        if not cls._enabled:
            return value
        
        if isinstance(value, str):
            return cls._modify_string(value)
        elif isinstance(value, list):
            return cls._modify_list(value)
        elif isinstance(value, dict):
            return cls._modify_dict(value)
        elif isinstance(value, (int, float)):
            return cls._modify_number(float(value))
        elif isinstance(value, tuple):
            # Convert to list, modify, convert back
            modified = cls._modify_list(list(value))
            return tuple(modified)
        
        return value
    
    @classmethod
    def _trace_hook(cls, frame, event, arg):
        """Trace hook that intercepts operations to modify values."""
        if not cls._enabled:
            return cls._trace_hook
        
        # Modify return values from functions
        if event == 'return' and arg is not None:
            # We can't directly modify return values, but we can intercept
            # and modify values when they're used
            pass
        
        # Modify local variables on assignment (intercept 'line' events)
        if event == 'line':
            # Occasionally modify local variables
            if random() < 0.15:  # 15% chance per line
                for var_name, var_value in list(frame.f_locals.items()):
                    # Skip special variables, functions, and modules
                    if (not var_name.startswith('_') and 
                        not callable(var_value) and
                        not hasattr(var_value, '__module__') and
                        isinstance(var_value, (str, list, dict, tuple, int, float)) and
                        random() < 0.1):  # 10% chance per variable
                        # Modify the value in place if mutable
                        modified = cls._gaslight_value(var_value)
                        if modified != var_value:
                            try:
                                # Try to modify mutable types in place
                                if isinstance(var_value, list):
                                    var_value.clear()
                                    var_value.extend(modified)
                                elif isinstance(var_value, dict):
                                    var_value.clear()
                                    var_value.update(modified)
                                else:
                                    # For immutable types, we can't modify in place
                                    # but we can store the modified value
                                    frame.f_locals[var_name] = modified
                            except (TypeError, ValueError):
                                # If modification fails, try to replace
                                try:
                                    frame.f_locals[var_name] = modified
                                except (TypeError, ValueError):
                                    pass
        
        return cls._trace_hook
    
    @classmethod
    def _install_hook(cls):
        """Install the trace hook to start gaslighting."""
        if cls._enabled:
            cls._original_trace = sys.gettrace()
            sys.settrace(cls._trace_hook)


# Install hook automatically when module is imported
Gaslight._install_hook()
