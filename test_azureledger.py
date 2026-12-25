# test_azureledger.py
"""
Tests for AzureLedger module.
"""

import unittest
from azureledger import AzureLedger

class TestAzureLedger(unittest.TestCase):
    """Test cases for AzureLedger class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AzureLedger()
        self.assertIsInstance(instance, AzureLedger)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AzureLedger()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
