"""
Seppuku - Objects that commit honorable suicide when they fail their mission.

Because sometimes objects need to take responsibility for their failures.

## How Seppuku Works

The Seppuku system implements a "mission/oath" pattern where objects are bound to
a condition that must remain true. If the condition fails, the object commits
"honorable suicide" (seppuku) and becomes unusable.

### The Seppuku Lifecycle:

1. **Initialization**: Wrap an object with `Seppuku(target)` or create a `SeppukuList`
2. **Mission Setting**: Define a mission function that returns True when the object is valid
3. **Operation**: Use the object normally - it behaves like the wrapped object
4. **Mission Check**: Before/after operations, the mission is checked automatically
5. **Seppuku**: If mission fails → object commits seppuku → all future access raises SeppukuError

### Key Methods:

- `set_mission(mission_func)`: Sets the mission/oath function
- `_check_mission()`: Validates the mission (called automatically)
- `_commit_seppuku()`: Performs the honorable suicide (irreversible)

### Example Flow:

```python
# Create a list with a mission: "must never be empty"
lst = SeppukuList([1, 2, 3])
lst.set_mission(lambda x: len(x) > 0)

lst.pop()  # OK: [1, 2] - mission still valid
lst.pop()  # OK: [1] - mission still valid  
lst.pop()  # MISSION FAILED! Seppuku committed
lst[0]     # Raises SeppukuError - object is dead
```

### Why This Exists:

This is intentionally absurd but functional code. It demonstrates:
- Wrapper patterns with delegation
- Custom exception handling
- Attribute interception via `__getattribute__`
- The concept of "contracts" or "invariants" in an absurd way

Perfect for making code reviewers question their life choices! 🗾
"""

from typing import Any, Callable, Optional, List as TypingList


class SeppukuError(Exception):
    """Exception raised when trying to use an object that committed seppuku."""
    
    def __init__(self, message: str = "The object committed seppuku"):
        self.message = message
        super().__init__(self.message)


class Seppuku:
    """
    Wrapper that makes objects commit seppuku (delete themselves) if they fail their mission.
    
    Once an object commits seppuku, any attempt to use it will raise SeppukuError.
    
    Example:
        >>> obj = Seppuku([1, 2, 3])
        >>> obj.set_mission(lambda x: len(x) > 0)
        >>> obj.value.pop()  # If list becomes empty, mission fails
        >>> obj.value  # Raises SeppukuError
    """
    
    def __init__(self, target: Any, mission: Optional[Callable[[Any], bool]] = None):
        """
        Initialize Seppuku wrapper.
        
        Args:
            target: Object to wrap
            mission: Optional mission/oath function that takes the object and returns bool
        """
        self._target = target
        self._mission = mission
        self._committed_seppuku = False
        self._original_type = type(target)
    
    def set_mission(self, mission: Callable[[Any], bool]):
        """
        Set the mission/oath for this object.
        
        Args:
            mission: Function that takes the object and returns True if mission succeeds
        """
        self._mission = mission
        self._check_mission()
    
    def _check_mission(self) -> bool:
        """
        Check if the mission is still valid - the honor guard.
        
        This method validates that the wrapped object still fulfills its mission/oath.
        It's called automatically before most operations on the wrapped object.
        
        How it works:
        1. First checks if seppuku was already committed (if so, raises SeppukuError immediately)
        2. If a mission is set, calls the mission function with the wrapped object
        3. If mission returns False → commits seppuku and raises SeppukuError
        4. If mission function raises an exception → commits seppuku and raises SeppukuError
        5. If mission returns True → object is still alive, returns True
        
        The mission function signature: `Callable[[Any], bool]`
        - Takes the wrapped object as argument
        - Returns True if mission is fulfilled, False if failed
        
        Returns:
            True if mission is valid and object is alive
            
        Raises:
            SeppukuError: If object already committed seppuku or mission failed
            
        Example:
            >>> obj = Seppuku([1, 2, 3])
            >>> obj.set_mission(lambda x: len(x) > 0)  # Mission: list must not be empty
            >>> obj.value.pop()  # OK, list still has items
            >>> obj.value.pop()  # OK, list still has items
            >>> obj.value.pop()  # Mission fails! Seppuku committed
            >>> obj.value  # Raises SeppukuError
        """
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        
        if self._mission is not None:
            try:
                mission_passed = self._mission(self._target)
                if not mission_passed:
                    self._commit_seppuku()
                    raise SeppukuError("The object committed seppuku")
            except SeppukuError:
                # Re-raise SeppukuError as-is
                raise
            except Exception as e:
                # If mission check itself fails, commit seppuku
                self._commit_seppuku()
                raise SeppukuError(f"The object committed seppuku (mission check failed: {e})")
        
        return True
    
    def _commit_seppuku(self):
        """
        Honorably delete the object - the seppuku ritual.
        
        This method performs the "honorable suicide" of the wrapped object:
        1. Sets the `_committed_seppuku` flag to True, marking the object as dead
        2. Sets `_target` to None, effectively destroying the reference to the wrapped object
        
        Once seppuku is committed:
        - The object cannot be accessed anymore (all access attempts raise SeppukuError)
        - The mission check will always fail
        - The object is effectively "dead" but the wrapper still exists (like a ghost)
        
        This is called automatically when:
        - The mission check fails (mission function returns False)
        - The mission check itself raises an exception
        
        Note: This is irreversible - once seppuku is committed, the object cannot be revived.
        """
        self._committed_seppuku = True
        self._target = None
    
    @property
    def value(self) -> Any:
        """
        Get the wrapped value.
        
        Returns:
            The wrapped object
            
        Raises:
            SeppukuError: If object committed seppuku
        """
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        
        # Check mission - this may commit seppuku if mission failed
        if self._mission is not None:
            try:
                mission_passed = self._mission(self._target)
                if not mission_passed:
                    self._commit_seppuku()
                    raise SeppukuError("The object committed seppuku")
            except SeppukuError:
                # Re-raise SeppukuError
                raise
            except Exception as e:
                # If mission check itself fails, commit seppuku
                self._commit_seppuku()
                raise SeppukuError(f"The object committed seppuku (mission check failed: {e})")
        
        return self._target
    
    def __getattribute__(self, name: str) -> Any:
        """Override to check seppuku status before accessing attributes."""
        # Don't check seppuku for internal attributes or Seppuku's own methods
        if name.startswith('_'):
            return object.__getattribute__(self, name)
        
        # Seppuku's own methods - don't delegate to wrapped object
        seppuku_methods = {'set_mission', 'value', '_check_mission', '_commit_seppuku'}
        if name in seppuku_methods:
            return object.__getattribute__(self, name)
        
        # Check if we're trying to access the value property
        if name == 'value':
            return object.__getattribute__(self, 'value')
        
        # For other attributes, check seppuku first
        if object.__getattribute__(self, '_committed_seppuku'):
            raise SeppukuError("The object committed seppuku")
        
        object.__getattribute__(self, '_check_mission')()
        
        # Try to get attribute from wrapped object
        target = object.__getattribute__(self, '_target')
        if target is None:
            raise SeppukuError("The object committed seppuku")
        
        return getattr(target, name)
    
    def __setattr__(self, name: str, value: Any):
        """Override to prevent setting attributes after seppuku."""
        if name.startswith('_'):
            object.__setattr__(self, name, value)
            return
        
        # Check seppuku before setting attributes
        if hasattr(self, '_committed_seppuku') and self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        
        # Set attribute on wrapped object
        if hasattr(self, '_target') and self._target is not None:
            setattr(self._target, name, value)
        else:
            object.__setattr__(self, name, value)
    
    def __repr__(self) -> str:
        """Representation."""
        if self._committed_seppuku:
            return "Seppuku(COMMITTED_SEPPUKU)"
        return f"Seppuku({repr(self._target)})"
    
    def __str__(self) -> str:
        """String representation."""
        if self._committed_seppuku:
            return "Seppuku(COMMITTED_SEPPUKU)"
        return str(self._target)
    
    def __bool__(self) -> bool:
        """Boolean conversion."""
        if self._committed_seppuku:
            return False
        return bool(self._target)
    
    def __len__(self) -> int:
        """Length."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return len(self._target)
    
    def __getitem__(self, key: Any) -> Any:
        """Indexing."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        self._check_mission()
        return self._target[key]
    
    def __setitem__(self, key: Any, value: Any):
        """Item assignment."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        self._target[key] = value
        # Check mission after modification (may commit seppuku)
        try:
            self._check_mission()
        except SeppukuError:
            # Seppuku was committed, re-raise
            raise
    
    def __delitem__(self, key: Any):
        """Item deletion."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        del self._target[key]
        # Check mission after modification (may commit seppuku)
        try:
            self._check_mission()
        except SeppukuError:
            # Seppuku was committed, re-raise
            raise
    
    def __iter__(self):
        """Iterator."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return iter(self._target)
    
    def __contains__(self, item: Any) -> bool:
        """Membership test."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return item in self._target
    
    def __add__(self, other: Any) -> Any:
        """Addition."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return self._target + other
    
    def __sub__(self, other: Any) -> Any:
        """Subtraction."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return self._target - other
    
    def __mul__(self, other: Any) -> Any:
        """Multiplication."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return self._target * other
    
    def __truediv__(self, other: Any) -> Any:
        """Division."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        return self._target / other
    
    def __eq__(self, other: Any) -> bool:
        """Equality."""
        if self._committed_seppuku:
            return False
        return self._target == other
    
    def __ne__(self, other: Any) -> bool:
        """Inequality."""
        if self._committed_seppuku:
            return True
        return self._target != other


class SeppukuList(list):
    """
    List that commits seppuku if it fails its mission.
    
    Example:
        >>> lst = SeppukuList([1, 2, 3])
        >>> lst.set_mission(lambda x: len(x) > 0)
        >>> lst.pop()  # If list becomes empty, mission fails
        >>> lst[0]  # Raises SeppukuError
    """
    
    def __init__(self, iterable: Optional[TypingList[Any]] = None, 
                 mission: Optional[Callable[[list], bool]] = None):
        """
        Initialize SeppukuList.
        
        Args:
            iterable: Initial items for the list
            mission: Optional mission function that takes the list and returns bool
        """
        super().__init__(iterable or [])
        self._mission = mission
        self._committed_seppuku = False
    
    def set_mission(self, mission: Callable[[list], bool]):
        """
        Set the mission/oath for this list.
        
        Args:
            mission: Function that takes the list and returns True if mission succeeds
        """
        self._mission = mission
        self._check_mission()
    
    def _check_mission(self):
        """Check if the mission is still valid."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
        
        if self._mission is not None:
            try:
                mission_passed = self._mission(self)
                if not mission_passed:
                    self._commit_seppuku()
                    raise SeppukuError("The object committed seppuku")
            except Exception as e:
                self._commit_seppuku()
                raise SeppukuError(f"The object committed seppuku (mission check failed: {e})")
    
    def _commit_seppuku(self):
        """
        Honorably delete the list - the seppuku ritual for SeppukuList.
        
        This method performs the "honorable suicide" of the list:
        1. Sets the `_committed_seppuku` flag to True, marking the list as dead
        2. Clears all items from the list (empties it)
        3. Changes the list's class to a dummy 'DeadList' class to make it unusable
        
        Once seppuku is committed:
        - All list operations will raise SeppukuError
        - The list is empty and cannot be modified
        - The list's type is changed to prevent normal list operations
        
        This is called automatically when:
        - The mission check fails after a list modification
        - The mission check itself raises an exception
        
        Note: This is irreversible - once seppuku is committed, the list cannot be revived.
        The list becomes a "zombie" - it exists but is completely unusable.
        """
        self._committed_seppuku = True
        self.clear()
        # Try to make the list unusable
        object.__setattr__(self, '__class__', type('DeadList', (), {}))
    
    def _ensure_alive(self):
        """Ensure the list hasn't committed seppuku."""
        if self._committed_seppuku:
            raise SeppukuError("The object committed seppuku")
    
    def append(self, item: Any):
        """Append item and check mission."""
        self._ensure_alive()
        super().append(item)
        self._check_mission()
    
    def extend(self, iterable: TypingList[Any]):
        """Extend list and check mission."""
        self._ensure_alive()
        super().extend(iterable)
        self._check_mission()
    
    def insert(self, index: int, item: Any):
        """Insert item and check mission."""
        self._ensure_alive()
        super().insert(index, item)
        self._check_mission()
    
    def remove(self, item: Any):
        """Remove item and check mission."""
        self._ensure_alive()
        super().remove(item)
        self._check_mission()
    
    def pop(self, index: int = -1) -> Any:
        """Pop item and check mission."""
        self._ensure_alive()
        result = super().pop(index)
        self._check_mission()
        return result
    
    def clear(self):
        """Clear list and check mission."""
        self._ensure_alive()
        super().clear()
        self._check_mission()
    
    def __getitem__(self, key: Any) -> Any:
        """Get item."""
        self._ensure_alive()
        return super().__getitem__(key)
    
    def __setitem__(self, key: Any, value: Any):
        """Set item."""
        self._ensure_alive()
        super().__setitem__(key, value)
        self._check_mission()
    
    def __delitem__(self, key: Any):
        """Delete item."""
        self._ensure_alive()
        super().__delitem__(key)
        self._check_mission()
    
    def __repr__(self) -> str:
        """Representation."""
        if self._committed_seppuku:
            return "SeppukuList(COMMITTED_SEPPUKU)"
        return f"SeppukuList({super().__repr__()})"
    
    def __str__(self) -> str:
        """String representation."""
        if self._committed_seppuku:
            return "SeppukuList(COMMITTED_SEPPUKU)"
        return super().__str__()

