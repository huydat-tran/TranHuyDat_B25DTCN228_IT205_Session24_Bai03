import re


class MemberCard:
    point_value_vnd = 1000

    def init(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    def earn_points(self, bill_amount):
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned

        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"

            return points_earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        return True, discount_amount


class System:
    def __init__(self):
        self.cards_database = []

    def _find_card(self, card_id):
        return next(
            (card for card in self.cards_database if card_id == card.card_id), None
        )

    def _display_menu(self):
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")

    def _view_cards(self):
        if not self.cards_database:
            print("Danh sách hiện đang trống")
            return

        print("\n=== DANH SÁCH THẺ THÀNH VIÊN ===")
        for i, card in enumerate(self.cards_database, 1):
            print(
                f"{i}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}"
            )

    def _register_card(self):
        print("\n=== ĐĂNG KÍ THẺ THÀNH VIÊN ===")
        card_id = input("Nhập mã thẻ: ").strip().upper()

        if not MemberCard.is_valid_card_id(card_id):
            print("Lỗi ID không hợp lệ. Yêu cầu viết theo định dạng (VD: RC12)")
            return

        if self._find_card(card_id):
            print("Mã thẻ đã tồn tại trong hệ thống")
            return

        name = input("Nhập tên khách hàng: ").strip()
        new_card = MemberCard(card_id, name)
        self.cards_database.append(new_card)

        print("\nĐăng ký thẻ thành viên thành công!")
        print(
            f"Mã thẻ: {new_card.card_id}\nTên khách hàng: {new_card.name}\nĐiểm ban đầu: {new_card.points}\nHạng thẻ: {new_card.tier}"
        )

    def _earn_points(self):
        print("\n=== TÍCH ĐIỂM ====")
        card_id = input("Nhập mã thẻ: ").strip().upper()

        card = self._find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ")
            return

        try:
            bill_amount = float(input("Nhập hóa đơn: "))

        except ValueError:
            print("Số tiền không hợp lệ")
            return

        old_tier = card.tier
        points_earned = card.earn_points(bill_amount)

        print(
            f"\nKhách hàng: {card.name}\nHóa đơn: {bill_amount:,.0f} VNĐ\nSố điểm được tích: {points_earned}\nTổng điểm hiện tại: {card.points}"
        )
        if old_tier != "VIP" and card.tier == "VIP":
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        print(f"Hạng thẻ hiện tại: {card.tier}")

    def _redeem_points(self):
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
        print(f"Tỷ giá hiện tại là: \n1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ\n")

        card_id = input("Nhập mã thẻ: ").strip().upper()

        card = self._find_card(card_id)

        if not card:
            print("Không tìm thấy mã thẻ")
            return

        try:
            points_to_use = int(input("Nhập số điểm muốn quy đổi: "))
        except ValueError:
            print("Số điểm không hơp lệ")
            return

        old_points = card.points
        success, discount = card.redeem_points(points_to_use)

        if success:
            print(
                f"\nĐã trừ {points_to_use} điểm.\nKhách hàng được giảm giá {discount:,.0f} VNĐ"
            )
            print(f"Số điểm còn lại: {card.points}\nHạng thẻ hiện tại: {card.tier}")
        else:
            print(
                f"\nKhông thể đổi điểm\nSố điểm muốn sử dụng vượt quá số điểm hiện có hoặc không hợp lệ\nĐiểm hiện tại: {old_points}\nSố điểm sau giao dịch: {card.points}"
            )

    def _update_rate(self):
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ")

        try:
            new_rate = int(input("Nhập tỷ giá mới cho 1 điểm: "))
        except ValueError:
            print("\nTỷ giá phải là số nguyên!")
            return

        if MemberCard.update_point_value(new_rate):
            print(
                f"\nCập nhật tỷ giá thành công!\nTỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,.0f} VNĐ"
            )
        else:
            print("\nTỷ giá không hợp lệ (phải > 0)!")

    def run(self):
        while True:
            self._display_menu()
            choice = input("Chọn chức năng (1-6): ").strip()

            match choice:
                case "1":
                    self._view_cards()
                case "2":
                    self._register_card()
                case "3":
                    self._earn_points()
                case "4":
                    self._redeem_points()
                case "5":
                    self._update_rate()
                case "6":
                    print("Đang thoát hệ thống")
                    break
                case _:
                    print("\nChức năng không tồn tại. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    app = System()
    app.run()
