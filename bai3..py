import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)


matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def normalize_match_id(match_id):
    return match_id.strip().upper()


def find_match(match_list, match_id):
    match_id = normalize_match_id(match_id)

    for match in match_list:
        if match["match_id"] == match_id:
            return match

    return None


def get_score_input(message):
    while True:
        try:
            score = int(input(message))

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(
                    f"Negative score input detected: {score}"
                )
                continue

            return score

        except ValueError as error:
            print(
                "Điểm số phải là số nguyên. "
                "Vui lòng nhập lại."
            )

            logging.error(
                f"Invalid score input. Error: {error}"
            )


def determine_winner(match):
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    print(
        f"{'Mã trận':<10} | "
        f"{'Đội A':<15} | "
        f"{'Đội B':<15} | "
        f"{'Tỷ số':<8} | "
        f"{'Trạng thái'}"
    )

    print("-" * 70)

    for match in match_list:
        try:
            score_a = match["score_a"]
            score_b = match["score_b"]

        except KeyError as error:
            print("Lỗi dữ liệu trận đấu.")
            logging.error(
                f"Missing key while displaying matches: {error}"
            )
            continue

        print(
            f"{match['match_id']:<10} | "
            f"{match['team_a']:<15} | "
            f"{match['team_b']:<15} | "
            f"{score_a}-{score_b:<6} | "
            f"{match['status']}"
        )

    print("\nHiển thị danh sách trận đấu thành công.")
    logging.info("User viewed the match list.")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = normalize_match_id(
        input("Nhập mã trận đấu: ")
    )

    if not match_id:
        print("Mã trận đấu không được để trống.")

        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    if find_match(match_list, match_id):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")

        logging.warning(
            f"Match ID {match_id} already exists."
        )
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")

        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    match_list.append(
        {
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    )

    print(
        f"Thành công: Đã thêm trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} added successfully"
    )


def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = normalize_match_id(
        input("Nhập mã trận đấu cần cập nhật: ")
    )

    match = find_match(match_list, match_id)

    if not match:
        print(
            f"Không tìm thấy trận đấu mang mã {match_id}."
        )

        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )
        return

    print(
        f"\nTrận đấu: "
        f"{match['team_a']} vs {match['team_b']} "
        f"({match['status']})"
    )

    score_a = get_score_input("Nhập điểm Đội A: ")
    score_b = get_score_input("Nhập điểm Đội B: ")

    match["score_a"] = score_a
    match["score_b"] = score_b

    if score_a == 0 and score_b == 0:

        confirm = input(
            "Tỷ số đang là 0-0. "
            "Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
        ).strip().lower()

        if confirm == "y":
            match["status"] = "Completed"
        else:
            match["status"] = "Pending"

    else:
        match["status"] = "Completed"

    print(
        f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}."
    )

    logging.info(
        f"Match {match_id} score updated successfully"
    )


def generate_report(match_list):
    """
    Sinh báo cáo thống kê.
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:

        if match["status"] != "Completed":
            continue

        winner = determine_winner(match)

        print(
            f"{match['match_id']}: "
            f"{match['team_a']} "
            f"{match['score_a']}-{match['score_b']} "
            f"{match['team_b']} | "
            f"Kết quả: {winner}"
        )

        completed_count += 1

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(
        f"\nTổng số trận đã hoàn thành: "
        f"{completed_count}"
    )

    logging.info(
        "User generated tournament report."
    )


def exit_program():
    """
    Thoát chương trình.
    """
    print("Đóng hệ thống...")

    logging.info(
        "Tournament system closed."
    )


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("=" * 50)

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_matches(matches)

        elif choice == "2":
            add_match(matches)

        elif choice == "3":
            update_score(matches)

        elif choice == "4":
            generate_report(matches)

        elif choice == "5":
            exit_program()
            break

        else:
            print("Lựa chọn không hợp lệ.")

            logging.warning(
                "Invalid menu choice selected"
            )


if __name__ == "__main__":
    main()