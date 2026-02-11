import unittest
import BankAccount

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount.BankAccount(100)

    def tearDown(self):
        self.account = None

    # Test if initial balance == 100
    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 100)

    # Test if deposit method += 50 with initial balance == 150
    def test_deposit_positive_amount(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    # Test if depositing <= 0 will raise the ValueError
    def test_deposit_zero_amount(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    # Test if withdrawing <= 0 will raise the ValueError
    def test_withdraw_zero_amount(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)

    # Test if withdrawing > balance will raise the ValueError
    def test_withdraw_more_than_balance(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(200)

if __name__ == '__main__':
    unittest.main()