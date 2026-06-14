'''
Hệ thống áp dụng 3 nguyên tắc Clean Code:
    -Quy tắc đặt tên (PEP 8): Tất cả các hàm và biến sử dụng danh từ/động từ dạng snake_case tường minh (ví dụ: roster_list, calculate_actual_pay). Loại bỏ hoàn toàn các biến một ký tự tối nghĩa.
    -Nguyên tắc Đơn nhiệm (Single Responsibility Principle - SRP): Mỗi hàm chỉ thực hiện đúng một nhiệm vụ duy nhất. Hàm tính toán độc lập với hàm nhập xuất dữ liệu. Hàm show_menu() tách biệt khỏi vòng lặp điều khiển.
    -Tài liệu hóa mã nguồn (Docstrings): Mọi hàm đều được cấu trúc khối tư liệu mô tả rõ ràng trách nhiệm, tham số vào (Args) và giá trị trả về (Returns).
Logging Strategy:
    -Tên file log: roster_app.log (Mã hóa font utf-8 để tránh lỗi hiển thị tiếng Việt).
    -Chế độ ghi: Viết tiếp (mode='a') để duy trì lịch sử đối soát quỹ lương qua các phiên làm việc của huấn luyện viên.
    -Định dạng (Format): [Thời gian] - [Cấp độ Log] - [Tin nhắn]
        -Cú pháp cấu hình: [%(asctime)s] - [%(levelname)s] - %(message)s
Phân tích Luồng xử lý hàm update_player_status(roster_list)
    -Input: roster_list (Danh sách mảng chứa các dictionary thông tin tuyển thủ).
    -Output: Không trả về giá trị (None). Trực tiếp cập nhật thay đổi vào dictionary của tuyển thủ tìm thấy và hiển thị thông báo thành công ra màn hình.
    -Exceptions (Lỗi hệ thống và cách bẫy):
    -ValueError: Bẫy khi HLV nhập chữ hoặc ký tự lạ tại ô nhập số tiền lương mới. Yêu cầu vòng lặp bắt nhập lại cho tới khi nhập số dương hợp lệ.
    -Mã giả (Pseudocode):

    HÀM update_player_status(roster_list):
        Nhập player_id từ bàn phím, cắt khoảng trắng và viết hoa (.strip().upper())
        TÌM tuyển thủ trong roster_list có player_id trùng khớp
        NẾU không tìm thấy:
            Ghi log WARNING "Failed to update player - Player ID [id] not found"
            In thông báo lỗi và THOÁT HÀM

        In ra thông tin hiện tại của tuyển thủ (Tên, Vị trí, Lương, Trạng thái)
        In menu chọn mục cập nhật (1. Cập nhật lương, 2. Cập nhật trạng thái)
        Nhập lựa chọn của HLV

        MATCH-CASE lựa chọn:
            CASE "1":
                VÒNG LẶP VÔ HẠN:
                    THỬ:
                        Nhập mức lương mới, chuyển sang kiểu float
                        NẾU lương <= 0:
                            In thông báo bắt buộc nhập số dương
                            TIẾP TỤC vòng lặp
                        Cập nhật lương mới vào dữ liệu tuyển thủ
                        Ghi log INFO "Updated player [id] salary from [cũ] to [mới]"
                        THOÁT vòng lặp số
                    BẮT LỖI ValueError:
                        In thông báo lỗi nhập chữ, yêu cầu nhập lại
            CASE "2":
                In menu chọn trạng thái mới (1. Active, 2. Benched)
                Nhập lựa chọn trạng thái
                NẾU chọn "1" -> cập nhật "Active"
                NẾU chọn "2" -> cập nhật "Benched"
                Ghi log INFO "Updated player [id] status to [trạng thái mới]"
'''

import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("roster_app.log", mode='a', encoding="utf-8")
    ]
)

def calculate_actual_pay(player: dict) -> float:
    """
    Tính toán số lương thực nhận thực tế dựa trên trạng thái thi đấu.
    Active: Hưởng 100% lương gốc.
    Benched: Hưởng 50% lương gốc.

    Args:
        player (dict): Dictionary thông tin của một tuyển thủ.

    Returns:
        float: Số lương thực nhận sau khi áp dụng bộ lọc trạng thái.
    """
    salary = player["salary"]
    status = player.get("status", "Unknown")
    
    if status == "Benched":
        return salary * 0.5
    return salary


def show_menu() -> None:
    """Hiển thị giao diện Menu bảng chức năng quản lý đội hình."""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
    print("1. Xem đội hình thi đấu hiện tại")
    print("2. Chiêu mộ tuyển thủ mới")
    print("3. Cập nhật lương & Trạng thái thi đấu")
    print("4. Báo cáo quỹ lương hàng tháng")
    print("5. Thoát hệ thống")
    print("==================================================")

def display_roster(roster_list: list) -> None:
    """Chức năng 1: Hiển thị danh sách đội hình hiện tại dạng bảng cột (Bẫy KeyError)."""
    logging.info("Coach viewed the team roster.")
    
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 75)
    
    for player in roster_list:
        try:
            p_id = player["player_id"]
            raw_name = player["name"]
            role = player["role"]
            salary = player["salary"]
            
            # Bẫy dữ liệu rỗng (Edge Case 1): Nếu thiếu key status, gán giá trị 'Unknown'
            status = player.get("status", "Unknown")
            
            # Xử lý hiển thị thêm nhãn [DỰ BỊ] nếu tuyển thủ ngồi ghế dự bị
            display_name = f"{raw_name} [DỰ BỊ]" if status == "Benched" else raw_name
            
            print(f"{p_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f}      | {status}")
        except KeyError as e:
            print(f"[Lỗi hiển thị] Tuyển thủ bị khuyết thông tin cốt lõi: {e}")
            logging.error(f"KeyError while displaying player information: {e}")


def sign_player(roster_list: list) -> None:
    """Chức năng 2: Chiêu mộ tuyển thủ mới (Bẫy số âm, trùng lặp và nhập chữ)."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()  # Xử lý mã rác (Edge Case 3)
    
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    # Kiểm tra trùng lặp mã ID tuyển thủ
    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    if not name or not role:
        print("Tên và vị trí thi đấu không được để trống.")
        return

    # Vòng lặp bẫy lỗi nhập số tiền lương mượt mà
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
                
            break  # Nhập số dương hợp lệ thành công, bẻ gãy vòng lặp
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name.title()}.")
    logging.info(f"Signed new player {name.title()} with salary {salary}")


def update_player_status(roster_list: list) -> None:
    """Chức năng 3: Cập nhật mức lương mới hoặc thay đổi trạng thái thi đấu."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break
            
    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}")
    
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    sub_choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    match sub_choice:
        case "1":
            while True:
                try:
                    new_salary_input = input("Nhập mức lương mới: ").strip()
                    new_salary = float(new_salary_input)
                    if new_salary <= 0:
                        print("Lương phải là số dương. Vui lòng nhập lại.")
                        continue
                    
                    old_salary = target_player["salary"]
                    target_player["salary"] = new_salary
                    print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                    logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                    break
                except ValueError:
                    print("Lương phải là số. Vui lòng nhập lại.")
        case "2":
            print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            new_status = "Active" if status_choice == "1" else "Benched"
            
            target_player["status"] = new_status
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status to {new_status}")
        case _:
            print("Lựa chọn cập nhật không hợp lệ.")


def generate_payroll_report(roster_list: list) -> None:
    """Chức năng 4: Kết xuất bảng báo cáo quỹ lương tháng tổng kết (Bẫy mất key hoàn toàn)."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 75)
    
    total_payroll = 0.0
    
    for player in roster_list:
        try:
            p_id = player["player_id"]
            name = player["name"]
            status = player.get("status", "Unknown")
            salary = player["salary"]  # Nếu mất key này hoàn toàn, sẽ kích hoạt khối ngoại lệ KeyError
            
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{p_id:<8} | {name:<15} | {status:<10} | {salary:,.1f}      | {actual_pay:,.1f}")
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {e}")
            print("-" * 75)
            print("Tổng quỹ lương hàng tháng: 0.0")
            return

    print("-" * 75)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main():
    roster = [
        {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        },
        {
            "player_id": "P02",
            "name": "Oner",
            "role": "Jungle",
            "salary": 3500.0,
            "status": "Active"
        },
        {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
    ]

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_roster(roster)
            case "2":
                sign_player(roster)
            case "3":
                update_player_status(roster)
            case "4":
                generate_report_data = roster.copy() # Bảo vệ danh sách gốc khi truyền dữ liệu
                generate_payroll_report(generate_report_data)
            case "5":
                logging.info("System shutting down. Goodbye!")
                print("\nCảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")

main()