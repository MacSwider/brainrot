"""
Absurd but functional types - because normal types are too mainstream.
"""

from .mersenne_twister import choice
import base64
from typing import Any, Callable, List, Optional, Union


class AntiFloat:
    """
    Float stored as a list of strings.
    
    Because storing numbers as numbers is too easy. Let's use strings!
    """
    
    def __init__(self, value: Union[float, int, str]):
        """
        Initialize AntiFloat with a value.
        
        Args:
            value: Numeric value to store as list of strings
        """
        if isinstance(value, str):
            # Try to parse if it's a string representation
            value = float(value)
        
        # Convert to string and split into list of characters
        str_value = str(float(value))
        self._parts = list(str_value)
    
    def __float__(self) -> float:
        """Convert back to float."""
        return float(''.join(self._parts))
    
    def __int__(self) -> int:
        """Convert to int."""
        return int(float(self))
    
    def __str__(self) -> str:
        """String representation."""
        return ''.join(self._parts)
    
    def __repr__(self) -> str:
        """Representation."""
        return f"AntiFloat({''.join(self._parts)})"
    
    def __add__(self, other: Any) -> 'AntiFloat':
        """Add with another value."""
        if isinstance(other, AntiFloat):
            return AntiFloat(float(self) + float(other))
        return AntiFloat(float(self) + float(other))
    
    def __sub__(self, other: Any) -> 'AntiFloat':
        """Subtract another value."""
        if isinstance(other, AntiFloat):
            return AntiFloat(float(self) - float(other))
        return AntiFloat(float(self) - float(other))
    
    def __mul__(self, other: Any) -> 'AntiFloat':
        """Multiply with another value."""
        if isinstance(other, AntiFloat):
            return AntiFloat(float(self) * float(other))
        return AntiFloat(float(self) * float(other))
    
    def __truediv__(self, other: Any) -> 'AntiFloat':
        """Divide by another value."""
        if isinstance(other, AntiFloat):
            return AntiFloat(float(self) / float(other))
        return AntiFloat(float(self) / float(other))
    
    def __lt__(self, other: Any) -> bool:
        """Less than comparison."""
        return float(self) < float(other)
    
    def __le__(self, other: Any) -> bool:
        """Less than or equal comparison."""
        return float(self) <= float(other)
    
    def __gt__(self, other: Any) -> bool:
        """Greater than comparison."""
        return float(self) > float(other)
    
    def __ge__(self, other: Any) -> bool:
        """Greater than or equal comparison."""
        return float(self) >= float(other)
    
    def __eq__(self, other: Any) -> bool:
        """Equality comparison."""
        return float(self) == float(other)
    
    def __ne__(self, other: Any) -> bool:
        """Inequality comparison."""
        return float(self) != float(other)
    
    @property
    def parts(self) -> List[str]:
        """Get the list of string parts."""
        return self._parts.copy()


class LazyString:
    """
    String composed only when accessed, from functions or fragments.
    
    Because evaluating strings immediately is too eager. Let's be lazy!
    """
    
    def __init__(self, *sources: Union[str, Callable[[], str]]):
        """
        Initialize LazyString with sources.
        
        Args:
            *sources: Strings or callables that return strings
        """
        self._sources = sources
        self._cached_value: Optional[str] = None
        self._evaluated = False
    
    def _evaluate(self) -> str:
        """Evaluate the string from sources."""
        if not self._evaluated:
            parts = []
            for source in self._sources:
                if callable(source):
                    parts.append(source())
                else:
                    parts.append(str(source))
            self._cached_value = ''.join(parts)
            self._evaluated = True
        return self._cached_value
    
    def __str__(self) -> str:
        """String representation - triggers evaluation."""
        return self._evaluate()
    
    def __repr__(self) -> str:
        """Representation."""
        return f"LazyString({len(self._sources)} sources)"
    
    def __len__(self) -> int:
        """Length - triggers evaluation."""
        return len(self._evaluate())
    
    def __getitem__(self, key: Union[int, slice]) -> str:
        """Indexing - triggers evaluation."""
        return self._evaluate()[key]
    
    def __add__(self, other: Any) -> str:
        """Concatenation - triggers evaluation."""
        return self._evaluate() + str(other)
    
    def __radd__(self, other: Any) -> str:
        """Right concatenation - triggers evaluation."""
        return str(other) + self._evaluate()
    
    def __contains__(self, item: str) -> bool:
        """Membership test - triggers evaluation."""
        return item in self._evaluate()
    
    def __eq__(self, other: Any) -> bool:
        """Equality - triggers evaluation."""
        return self._evaluate() == str(other)
    
    def __ne__(self, other: Any) -> bool:
        """Inequality - triggers evaluation."""
        return self._evaluate() != str(other)
    
    def reset(self):
        """Reset evaluation cache."""
        self._evaluated = False
        self._cached_value = None


class GhostValue:
    """
    Value invisible in debugger but working logically.
    
    Uses __getattribute__ and __setattr__ tricks to hide from debuggers.
    """
    
    def __init__(self, value: Any):
        """
        Initialize GhostValue.
        
        Args:
            value: Value to store (but hide from debuggers)
        """
        # Store in a way that's harder to inspect
        object.__setattr__(self, '_ghost_' + str(id(self)), value)
        self._ghost_key = '_ghost_' + str(id(self))
    
    def __getattribute__(self, name: str) -> Any:
        """Get attribute - hide ghost value from normal inspection."""
        if name.startswith('_ghost_') and name != '_ghost_key':
            return object.__getattribute__(self, name)
        if name == 'value':
            # Allow access via .value property
            key = object.__getattribute__(self, '_ghost_key')
            return object.__getattribute__(self, key)
        return object.__getattribute__(self, name)
    
    def __setattr__(self, name: str, value: Any):
        """Set attribute."""
        if name.startswith('_ghost_'):
            object.__setattr__(self, name, value)
        else:
            object.__setattr__(self, name, value)
    
    def __repr__(self) -> str:
        """Representation - don't reveal the value."""
        return "GhostValue(???)"
    
    def __str__(self) -> str:
        """String representation."""
        return str(self.value)
    
    def __int__(self) -> int:
        """Convert to int."""
        return int(self.value)
    
    def __float__(self) -> float:
        """Convert to float."""
        return float(self.value)
    
    def __bool__(self) -> bool:
        """Boolean conversion."""
        return bool(self.value)
    
    def __eq__(self, other: Any) -> bool:
        """Equality comparison."""
        return self.value == other
    
    def __ne__(self, other: Any) -> bool:
        """Inequality comparison."""
        return self.value != other
    
    def __lt__(self, other: Any) -> bool:
        """Less than comparison."""
        return self.value < other
    
    def __le__(self, other: Any) -> bool:
        """Less than or equal comparison."""
        return self.value <= other
    
    def __gt__(self, other: Any) -> bool:
        """Greater than comparison."""
        return self.value > other
    
    def __ge__(self, other: Any) -> bool:
        """Greater than or equal comparison."""
        return self.value >= other
    
    @property
    def value(self) -> Any:
        """Get the actual value."""
        key = object.__getattribute__(self, '_ghost_key')
        return object.__getattribute__(self, key)


class Pointer:
    """
    Regular pointer - reference to a value.
    
    Because Python doesn't have pointers, but we can pretend!
    """
    
    def __init__(self, target: Any = None):
        """
        Initialize Pointer.
        
        Args:
            target: Initial value to point to
        """
        self._target = target
    
    @property
    def value(self) -> Any:
        """Get the value being pointed to."""
        return self._target
    
    @value.setter
    def value(self, val: Any):
        """Set the value being pointed to."""
        self._target = val
    
    def __repr__(self) -> str:
        """Representation."""
        return f"Pointer({repr(self._target)})"
    
    def __str__(self) -> str:
        """String representation."""
        return str(self._target)
    
    def __int__(self) -> int:
        """Convert to int."""
        return int(self._target)
    
    def __float__(self) -> float:
        """Convert to float."""
        return float(self._target)
    
    def __bool__(self) -> bool:
        """Boolean conversion."""
        return bool(self._target)
    
    def __eq__(self, other: Any) -> bool:
        """Equality comparison."""
        return self._target == other
    
    def __ne__(self, other: Any) -> bool:
        """Inequality comparison."""
        return self._target != other
    
    def __lt__(self, other: Any) -> bool:
        """Less than comparison."""
        return self._target < other
    
    def __le__(self, other: Any) -> bool:
        """Less than or equal comparison."""
        return self._target <= other
    
    def __gt__(self, other: Any) -> bool:
        """Greater than comparison."""
        return self._target > other
    
    def __ge__(self, other: Any) -> bool:
        """Greater than or equal comparison."""
        return self._target >= other
    
    def __add__(self, other: Any) -> Any:
        """Addition."""
        return self._target + other
    
    def __sub__(self, other: Any) -> Any:
        """Subtraction."""
        return self._target - other
    
    def __mul__(self, other: Any) -> Any:
        """Multiplication."""
        return self._target * other
    
    def __truediv__(self, other: Any) -> Any:
        """Division."""
        return self._target / other


class SchrödingerVar:
    """
    Variable randomly choosing value only when read or compared.
    
    Like Schrödinger's cat - the value is both all values and none until observed!
    """
    
    def __init__(self, *possible_values: Any):
        """
        Initialize SchrödingerVar with possible values.
        
        Args:
            *possible_values: Possible values this variable can take
        """
        if not possible_values:
            raise ValueError("SchrödingerVar needs at least one possible value")
        self._possible_values = list(possible_values)
        self._current_value: Optional[Any] = None
        self._locked = False
    
    def _observe(self) -> Any:
        """Observe the variable - randomly pick a value each time."""
        # If locked, return current value
        if self._locked and self._current_value is not None:
            return self._current_value
        # Always pick a new random value (like quantum observation)
        self._current_value = choice(self._possible_values)
        return self._current_value
    
    def reset(self):
        """Reset observation - value becomes uncertain again (clears cache)."""
        self._current_value = None
    
    def lock(self):
        """Lock the current value - stops random changes on observation."""
        if self._current_value is None:
            self._observe()
        # Store that we're locked
        self._locked = True
    
    def unlock(self):
        """Unlock - allows random changes again."""
        self._locked = False
    
    def __repr__(self) -> str:
        """Representation."""
        if self._current_value is None:
            return f"SchrödingerVar({len(self._possible_values)} possibilities)"
        return f"SchrödingerVar({repr(self._current_value)})"
    
    def __str__(self) -> str:
        """String representation - triggers observation."""
        return str(self._observe())
    
    def __int__(self) -> int:
        """Convert to int - triggers observation."""
        return int(self._observe())
    
    def __float__(self) -> float:
        """Convert to float - triggers observation."""
        return float(self._observe())
    
    def __bool__(self) -> bool:
        """Boolean conversion - triggers observation."""
        return bool(self._observe())
    
    def __eq__(self, other: Any) -> bool:
        """Equality comparison - triggers observation."""
        return self._observe() == other
    
    def __ne__(self, other: Any) -> bool:
        """Inequality comparison - triggers observation."""
        return self._observe() != other
    
    def __lt__(self, other: Any) -> bool:
        """Less than comparison - triggers observation."""
        return self._observe() < other
    
    def __le__(self, other: Any) -> bool:
        """Less than or equal comparison - triggers observation."""
        return self._observe() <= other
    
    def __gt__(self, other: Any) -> bool:
        """Greater than comparison - triggers observation."""
        return self._observe() > other
    
    def __ge__(self, other: Any) -> bool:
        """Greater than or equal comparison - triggers observation."""
        return self._observe() >= other
    
    def __add__(self, other: Any) -> Any:
        """Addition - triggers observation."""
        return self._observe() + other
    
    def __sub__(self, other: Any) -> Any:
        """Subtraction - triggers observation."""
        return self._observe() - other
    
    def __mul__(self, other: Any) -> Any:
        """Multiplication - triggers observation."""
        return self._observe() * other
    
    def __truediv__(self, other: Any) -> Any:
        """Division - triggers observation."""
        return self._observe() / other
    
    @property
    def value(self) -> Any:
        """Get the current observed value."""
        return self._observe()
    
    @property
    def possible_values(self) -> List[Any]:
        """Get all possible values."""
        return self._possible_values.copy()

