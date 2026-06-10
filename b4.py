import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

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


def calculate_actual_pay(player):
    """
    Tính lương thực nhận.
    """

    if player["status"] == "Benched":
        return player["salary"] * 0.5

    return player["salary"]


def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """

    logging.info("Coach viewed the team roster.")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<20} | "
        f"{'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}"
    )

    print("-" * 80)

    for player in roster_list:

        try:
            status = player["status"]

        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == "Benched":
            name += " [DỰ BỊ]"

        print(
            f"{player['player_id']:<8} | "
            f"{name:<20} | "
            f"{player['role']:<15} | "
            f"{player['salary']:<12,.1f} | "
            f"{status}"
        )


def sign_player(roster_list):

    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")

            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}"
            )
            return

    name = input("Nhập tên tuyển thủ: ").title()
    role = input("Nhập vị trí thi đấu: ").title()

    while True:
        try:
            salary = float(
                input("Nhập mức lương hàng tháng: ")
            )

            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue

            break

        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")

            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )

    logging.info(
        f"Signed new player {name} with salary {salary}"
    )

    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")


def update_player_status(roster_list):

    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    player_found = None

    for player in roster_list:
        if player["player_id"] == player_id:
            player_found = player
            break

    if player_found is None:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")

        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return

    print(f"\nTuyển thủ: {player_found['name']}")
    print(f"Vị trí: {player_found['role']}")
    print(f"Lương hiện tại: {player_found['salary']}")
    print(f"Trạng thái hiện tại: {player_found['status']}")

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input("Chọn: ")

    if choice == "1":

        while True:

            try:
                new_salary = float(
                    input("Nhập mức lương mới: ")
                )

                if new_salary <= 0:
                    print("Lương phải lớn hơn 0.")
                    continue

                old_salary = player_found["salary"]

                player_found["salary"] = new_salary

                logging.info(
                    f"Updated player {player_id} salary "
                    f"from {old_salary} to {new_salary}"
                )

                print("Cập nhật thành công.")
                break

            except ValueError:
                print("Lương phải là số.")

    elif choice == "2":

        print("1. Active")
        print("2. Benched")

        status_choice = input("Chọn: ")

        old_status = player_found["status"]

        if status_choice == "1":
            player_found["status"] = "Active"

        elif status_choice == "2":
            player_found["status"] = "Benched"

        logging.info(
            f"Updated player {player_id} "
            f"status from {old_status} "
            f"to {player_found['status']}"
        )

        print("Cập nhật thành công.")


def generate_payroll_report(roster_list):

    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total_payroll = 0

    try:

        for player in roster_list:

            actual_pay = calculate_actual_pay(player)

            total_payroll += actual_pay

        print(f"Tổng quỹ lương hàng tháng: {total_payroll}")

        logging.info(
            f"Generated monthly payroll report. "
            f"Total: {total_payroll}"
        )

    except KeyError as error:

        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

        logging.error(
            f"Missing key while generating payroll report: {error}"
        )


def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH =====")
        print("1. Xem đội hình")
        print("2. Chiêu mộ tuyển thủ")
        print("3. Cập nhật tuyển thủ")
        print("4. Báo cáo quỹ lương")
        print("5. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            logging.info("System shutdown.")
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()