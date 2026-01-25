"""
Mersenne Twister (MT19937) - A proper pseudorandom number generator.

Because using Python's random module is too mainstream.
"""

import time
from typing import List


class MersenneTwister:
    """
    Mersenne Twister MT19937 implementation.
    
    A 32-bit pseudorandom number generator with period 2^19937 - 1.
    """
    
    # MT19937 constants
    _N = 624
    _M = 397
    _MATRIX_A = 0x9908b0df
    _UPPER_MASK = 0x80000000
    _LOWER_MASK = 0x7fffffff
    
    def __init__(self, seed: int = None):
        """
        Initialize Mersenne Twister with seed.
        
        Args:
            seed: Seed value. If None, uses current time.
        """
        if seed is None:
            seed = int(time.time() * 1000000) & 0xffffffff
        
        self._mt: List[int] = [0] * self._N
        self._index = 0
        self._mt[0] = seed & 0xffffffff
        
        for i in range(1, self._N):
            self._mt[i] = (1812433253 * (self._mt[i - 1] ^ (self._mt[i - 1] >> 30)) + i) & 0xffffffff
    
    def _generate_numbers(self):
        """Generate next batch of random numbers."""
        for i in range(self._N):
            y = (self._mt[i] & self._UPPER_MASK) + (self._mt[(i + 1) % self._N] & self._LOWER_MASK)
            self._mt[i] = self._mt[(i + self._M) % self._N] ^ (y >> 1)
            if y % 2 != 0:
                self._mt[i] ^= self._MATRIX_A
    
    def random_int32(self) -> int:
        """
        Generate a random 32-bit integer.
        
        Returns:
            Random integer in range [0, 2^32 - 1]
        """
        if self._index == 0:
            self._generate_numbers()
        
        y = self._mt[self._index]
        y ^= (y >> 11)
        y ^= (y << 7) & 0x9d2c5680
        y ^= (y << 15) & 0xefc60000
        y ^= (y >> 18)
        
        self._index = (self._index + 1) % self._N
        
        return y & 0xffffffff
    
    def random(self) -> float:
        """
        Generate a random float in [0.0, 1.0).
        
        Returns:
            Random float in range [0.0, 1.0)
        """
        return self.random_int32() / 4294967296.0
    
    def randint(self, a: int, b: int) -> int:
        """
        Generate a random integer in [a, b].
        
        Args:
            a: Lower bound (inclusive)
            b: Upper bound (inclusive)
            
        Returns:
            Random integer in range [a, b]
        """
        if a > b:
            a, b = b, a
        return a + int(self.random() * (b - a + 1))
    
    def choice(self, sequence):
        """
        Choose a random element from a sequence.
        
        Args:
            sequence: Sequence to choose from
            
        Returns:
            Random element from sequence
        """
        if not sequence:
            raise IndexError("Cannot choose from empty sequence")
        return sequence[self.randint(0, len(sequence) - 1)]
    
    def shuffle(self, x: List):
        """
        Shuffle a list in place using Fisher-Yates algorithm.
        
        Args:
            x: List to shuffle (modified in place)
        """
        for i in range(len(x) - 1, 0, -1):
            j = self.randint(0, i)
            x[i], x[j] = x[j], x[i]


# Global Mersenne Twister instance
_mt = MersenneTwister()


def random() -> float:
    """Generate a random float in [0.0, 1.0)."""
    return _mt.random()


def choice(sequence):
    """Choose a random element from a sequence."""
    return _mt.choice(sequence)


def shuffle(x: List):
    """Shuffle a list in place."""
    return _mt.shuffle(x)


def randint(a: int, b: int) -> int:
    """Generate a random integer in [a, b]."""
    return _mt.randint(a, b)

