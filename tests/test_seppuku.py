"""
Tests for Seppuku feature - objects that commit honorable suicide on mission failure.

Run with: python -m unittest tests.test_seppuku
"""

import unittest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from brainrot import Seppuku, SeppukuList, SeppukuError



class TestSeppukuBasic(unittest.TestCase):
    """Basic tests for Seppuku wrapper class."""
    
    def test_seppuku_initialization(self):
        """Test Seppuku initialization."""
        obj = Seppuku([1, 2, 3])
        self.assertEqual(obj.value, [1, 2, 3])
        self.assertFalse(obj._committed_seppuku)
    
    def test_seppuku_with_mission(self):
        """Test Seppuku with a mission that passes."""
        obj = Seppuku([1, 2, 3])
        obj.set_mission(lambda x: len(x) > 0)
        self.assertEqual(obj.value, [1, 2, 3])
    
    def test_seppuku_mission_failure(self):
        """Test Seppuku commits seppuku when mission fails."""
        my_list = [1, 2, 3]
        obj = Seppuku(my_list)
        obj.set_mission(lambda x: len(x) > 0)  # Mission: list must not be empty
        
        # Remove items until empty
        obj.value.pop()
        self.assertEqual(len(obj.value), 2)
        
        obj.value.pop()
        self.assertEqual(len(obj.value), 1)
        
        # Remove last item - mission should fail
        obj.value.pop()
        
        # Now accessing should raise SeppukuError
        with self.assertRaises(SeppukuError) as context:
            _ = obj.value
        self.assertIn("committed seppuku", str(context.exception))
    
    def test_seppuku_after_seppuku(self):
        """Test that object raises error after committing seppuku."""
        obj = Seppuku([1])
        obj.set_mission(lambda x: len(x) > 0)
        
        # Trigger seppuku
        obj.value.pop()
        
        # All operations should fail
        with self.assertRaises(SeppukuError):
            _ = obj.value
        
        with self.assertRaises(SeppukuError):
            _ = len(obj)
        
        with self.assertRaises(SeppukuError):
            _ = obj[0]
    
    def test_seppuku_getitem(self):
        """Test Seppuku indexing."""
        obj = Seppuku([1, 2, 3])
        self.assertEqual(obj[0], 1)
        self.assertEqual(obj[1], 2)
        
        obj.set_mission(lambda x: len(x) > 0)
        obj.value.pop()
        obj.value.pop()
        obj.value.pop()
        
        with self.assertRaises(SeppukuError):
            _ = obj[0]
    
    def test_seppuku_custom_object(self):
        """Test Seppuku with custom object."""
        class Counter:
            def __init__(self, value):
                self.value = value
        
        counter = Counter(5)
        obj = Seppuku(counter)
        obj.set_mission(lambda c: c.value < 10)
        
        self.assertEqual(obj.value.value, 5)
        obj.value.value = 9
        self.assertEqual(obj.value.value, 9)
        
        obj.value.value = 10  # Mission fails
        with self.assertRaises(SeppukuError):
            _ = obj.value.value


class TestSeppukuListBasic(unittest.TestCase):
    """Basic tests for SeppukuList class."""
    
    def test_seppuku_list_initialization(self):
        """Test SeppukuList initialization."""
        lst = SeppukuList([1, 2, 3])
        self.assertEqual(lst, [1, 2, 3])
        self.assertFalse(lst._committed_seppuku)
    
    def test_seppuku_list_with_mission(self):
        """Test SeppukuList with a mission that passes."""
        lst = SeppukuList([1, 2, 3])
        lst.set_mission(lambda x: len(x) > 0)
        self.assertEqual(len(lst), 3)
    
    def test_seppuku_list_pop(self):
        """Test SeppukuList pop."""
        lst = SeppukuList([1, 2, 3])
        lst.set_mission(lambda x: len(x) >= 2)
        
        self.assertEqual(lst.pop(), 3)
        self.assertEqual(len(lst), 2)
        
        # This should trigger seppuku
        self.assertEqual(lst.pop(), 2)
        
        # Now accessing should fail
        with self.assertRaises(SeppukuError):
            _ = lst[0]
    
    def test_seppuku_list_getitem(self):
        """Test SeppukuList indexing."""
        lst = SeppukuList([1, 2, 3])
        self.assertEqual(lst[0], 1)
        self.assertEqual(lst[1], 2)
        
        lst.set_mission(lambda x: len(x) > 0)
        lst.clear()
        
        with self.assertRaises(SeppukuError):
            _ = lst[0]
    
    def test_seppuku_list_setitem(self):
        """Test SeppukuList item assignment."""
        lst = SeppukuList([1, 2, 3])
        lst[0] = 10
        self.assertEqual(lst[0], 10)
        
        lst.set_mission(lambda x: all(i > 0 for i in x))
        # Setting negative value should trigger seppuku
        lst[0] = -1
        
        with self.assertRaises(SeppukuError):
            _ = lst[0]


class TestSeppukuError(unittest.TestCase):
    """Tests for SeppukuError exception."""
    
    def test_seppuku_error_message(self):
        """Test SeppukuError default message."""
        error = SeppukuError()
        self.assertEqual(str(error), "The object committed seppuku")
    
    def test_seppuku_error_custom_message(self):
        """Test SeppukuError with custom message."""
        error = SeppukuError("Custom message")
        self.assertEqual(str(error), "Custom message")
    
    def test_seppuku_error_is_exception(self):
        """Test that SeppukuError is an Exception."""
        self.assertTrue(issubclass(SeppukuError, Exception))


class TestSeppukuIntegration(unittest.TestCase):
    """Integration tests for Seppuku feature."""
    
    def test_multiple_seppuku_objects(self):
        """Test multiple Seppuku objects independently."""
        obj1 = Seppuku([1, 2, 3])
        obj2 = Seppuku([4, 5, 6])
        
        obj1.set_mission(lambda x: len(x) > 0)
        obj2.set_mission(lambda x: len(x) > 0)
        
        obj1.value.pop()
        obj1.value.pop()
        obj1.value.pop()
        
        # obj1 should be dead, obj2 should still work
        with self.assertRaises(SeppukuError):
            _ = obj1.value
        
        self.assertEqual(obj2.value, [4, 5, 6])
    
    def test_seppuku_list_with_numeric_mission(self):
        """Test SeppukuList with numeric mission."""
        lst = SeppukuList([10, 20, 30])
        lst.set_mission(lambda x: sum(x) > 50)
        
        self.assertEqual(sum(lst), 60)
        
        # Remove one item - still OK
        lst.pop()
        self.assertEqual(sum(lst), 30)
        
        # Mission fails - accessing should raise error
        with self.assertRaises(SeppukuError):
            _ = lst[0]
    
    def test_seppuku_with_dict_mission(self):
        """Test Seppuku with dictionary and complex mission."""
        data = {"items": [1, 2, 3], "count": 3}
        obj = Seppuku(data)
        obj.set_mission(lambda d: d["count"] == len(d["items"]))
        
        self.assertEqual(obj.value["count"], 3)
        
        # Update both - mission still passes
        obj.value["items"].append(4)
        obj.value["count"] = 4
        self.assertEqual(obj.value["count"], 4)
        
        # Break the invariant - mission fails
        obj.value["count"] = 5
        with self.assertRaises(SeppukuError):
            _ = obj.value


class TestSeppukuEdgeCases(unittest.TestCase):
    """Edge case tests for Seppuku."""
    
    def test_seppuku_empty_list_mission(self):
        """Test Seppuku with empty list and mission."""
        obj = Seppuku([])
        # Setting mission on empty list should trigger seppuku if mission fails
        obj.set_mission(lambda x: len(x) > 0)
        
        # Accessing should raise error
        with self.assertRaises(SeppukuError):
            _ = obj.value
    
    def test_seppuku_no_mission(self):
        """Test Seppuku without mission."""
        obj = Seppuku([1, 2, 3])
        # Should work fine without mission
        self.assertEqual(obj.value, [1, 2, 3])
        self.assertEqual(len(obj), 3)
    
    def test_seppuku_list_append(self):
        """Test SeppukuList append operation."""
        lst = SeppukuList([1, 2])
        lst.set_mission(lambda x: len(x) >= 2)
        
        lst.append(3)
        self.assertEqual(len(lst), 3)
        
        # Remove items until mission fails
        lst.pop()
        lst.pop()
        
        # Append should trigger seppuku check
        with self.assertRaises(SeppukuError):
            lst.append(4)
    
    def test_seppuku_list_extend(self):
        """Test SeppukuList extend operation."""
        lst = SeppukuList([1, 2])
        lst.set_mission(lambda x: len(x) >= 2)
        
        lst.extend([3, 4])
        self.assertEqual(len(lst), 4)
        
        # Clear and extend should trigger seppuku
        lst.clear()
        with self.assertRaises(SeppukuError):
            lst.extend([1, 2])


if __name__ == '__main__':
    unittest.main()
