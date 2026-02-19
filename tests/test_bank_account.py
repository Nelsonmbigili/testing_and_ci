import pytest
from bank_account.bank_account import BankAccount

@pytest.fixture
def start_account():
    return BankAccount(100)

def test_init_valid():
    acc = BankAccount(50)
    assert acc.balance == 50

def test_init_invalid():
    with pytest.raises(ValueError, match="Initial balance cannot be negative"):
        BankAccount(-10)

def test_deposit_valid(start_account):
    start_account.deposit(50)
    assert start_account.balance == 150

def test_deposit_invalid(start_account):
    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        start_account.deposit(0)
    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        start_account.deposit(-10)

def test_withdraw_valid(start_account):
    start_account.withdraw(40)
    assert start_account.balance == 60

def test_withdraw_invalid_amount(start_account):
    with pytest.raises(ValueError, match="Withdraw amount must be positive"):
        start_account.withdraw(-5)

def test_withdraw_insufficient_funds(start_account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        start_account.withdraw(200)

def test_transfer_valid(start_account):
    other = BankAccount(0)
    start_account.transfer_to(other, 50)
    assert start_account.balance == 50
    assert other.balance == 50

def test_transfer_invalid_target(start_account):
    with pytest.raises(ValueError, match="Target must be a BankAccount"):
        start_account.transfer_to("Not An Account", 10)

def test_transfer_insufficient_funds(start_account):
    other = BankAccount(0)

    with pytest.raises(ValueError, match="Insufficient funds"):
        start_account.transfer_to(other, 500)