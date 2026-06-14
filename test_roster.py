import unittest
# Import hàm cần kiểm thử từ file ex04.py
from ex04 import calculate_actual_pay

class TestRosterPayroll(unittest.TestCase):

    def test_calculate_pay_active_player(self):
        """Test Case 1: Tuyển thủ Active phải nhận đúng 100% lương gốc"""
        active_player = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }
        actual_salary = calculate_actual_pay(active_player)
        self.assertEqual(actual_salary, 5000.0, "Thất bại: Tuyển thủ Active phải nhận 100% lương.")

    def test_calculate_pay_benched_player(self):
        """Test Case 2: Tuyển thủ Benched phải nhận đúng 50% lương gốc"""
        benched_player = {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
        actual_salary = calculate_actual_pay(benched_player)
        self.assertEqual(actual_salary, 3000.0, "Thất bại: Tuyển thủ Benched phải bị giảm 50% lương.")

    def test_calculate_pay_missing_status_default(self):
        """Test Case mở rộng: Nếu khuyết thiếu trạng thái status, mặc định tính 100% lương"""
        unknown_player = {
            "player_id": "P04",
            "name": "Zeus",
            "role": "Top Lane",
            "salary": 4000.0
            # Không có key 'status'
        }
        actual_salary = calculate_actual_pay(unknown_player)
        self.assertEqual(actual_salary, 4000.0, "Thất bại: Trạng thái không rõ mặc định phải nhận 100% lương gốc.")

unittest.main()