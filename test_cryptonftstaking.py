# test_cryptonftstaking.py
"""
Tests for CryptoNFTStaking module.
"""

import unittest
from cryptonftstaking import CryptoNFTStaking

class TestCryptoNFTStaking(unittest.TestCase):
    """Test cases for CryptoNFTStaking class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTStaking()
        self.assertIsInstance(instance, CryptoNFTStaking)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTStaking()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
