"""
Core brainrot functions - the most absurd but functional utilities.
"""

from .mersenne_twister import random, shuffle
from typing import Any, Callable, Dict, Optional, Union


def casino(value: Any, cases: Dict[Any, Callable[[], Any]], default: Optional[Callable[[], Any]] = None) -> Any:
    """
    Pseudo-switch acting like a random chain of elif.
    
    Instead of matching the value directly, it randomly checks cases until one matches.
    Because deterministic control flow is boring!
    
    Args:
        value: Value to match against
        cases: Dictionary mapping values to callable functions
        default: Optional default callable if no case matches
        
    Returns:
        Result of the matched case, or default if provided
        
    Raises:
        KeyError: If no case matches and no default is provided
    """
    # Convert cases to list and shuffle for randomness
    case_items = list(cases.items())
    shuffle(case_items)
    
    # Check each case randomly
    for case_value, case_func in case_items:
        if case_value == value:
            return case_func()
    
    # If no match found, use default
    if default is not None:
        return default()
    
    raise KeyError(f"No case matched for value: {value}")


def maybe(probability_true: float = 0.5, exception_probability: float = 0.1) -> bool:
    """
    Bool according to whim - sometimes True, sometimes False, sometimes exception.
    
    Because why should booleans be predictable?
    
    Args:
        probability_true: Probability of returning True (0.0 to 1.0)
        exception_probability: Probability of raising an exception (0.0 to 1.0)
        
    Returns:
        True or False (sometimes)
        
    Raises:
        RuntimeError: Sometimes, just because
    """
    rand = random()
    
    # Check if we should raise an exception
    if rand < exception_probability:
        raise RuntimeError("maybe() decided to raise an exception. Because reasons.")
    
    # Otherwise return True or False based on probability
    return random() < probability_true

