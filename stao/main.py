from data.players import player_records

from utils.item_utils import (
    open_treasure_chest,
    buy_item
)

from utils.battle_utils import (
    fight_monster
)

from reports.dungeon_report import (
    display_players,
    show_leaderboard
)


def main():

    while True:

        print(
            "\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE ====="
        )

        print("1. Hiển thị danh sách người chơi")
        print("2. Mở rương báu ngẫu nhiên")
        print("3. Mua vật phẩm trong cửa hàng")
        print("4. Chiến đấu với quái vật")
        print("5. Xem bảng xếp hạng người chơi")
        print("6. Thoát chương trình")

        try:

            choice = int(
                input(
                    "Chọn chức năng (1-6): "
                )
            )

            if choice == 1:
                display_players(player_records)

            elif choice == 2:
                open_treasure_chest(player_records)

            elif choice == 3:
                buy_item(player_records)

            elif choice == 4:
                fight_monster(player_records)

            elif choice == 5:
                show_leaderboard(player_records)

            elif choice == 6:
                print(
                    "Cảm ơn bạn đã tham gia Rikkei Dungeon!"
                )
                break

            else:
                print(
                    "Vui lòng chọn từ 1 đến 6."
                )

        except ValueError:
            print(
                "Vui lòng nhập số từ 1 đến 6."
            )


if __name__ == "__main__":
    main()