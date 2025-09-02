"""
Model để quản lý dữ liệu tài khoản
"""
from typing import List
from dataclasses import dataclass

@dataclass
class Account:
    username: str
    password: str = "123456"

class AccountModel:
    def __init__(self):
        self.accounts: List[Account] = []
    
    def parse_accounts_from_text(self, text: str) -> List[Account]:
        """
        Phân tích danh sách tài khoản từ text input
        Mỗi dòng là một tài khoản
        """
        accounts = []
        lines = text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if line:  # Bỏ qua dòng trống
                accounts.append(Account(username=line))
        
        return accounts
    
    def set_accounts(self, accounts: List[Account]):
        """Thiết lập danh sách tài khoản"""
        self.accounts = accounts
    
    def get_accounts(self) -> List[Account]:
        """Lấy danh sách tài khoản"""
        return self.accounts
    
    def get_account_count(self) -> int:
        """Lấy số lượng tài khoản"""
        return len(self.accounts)
