from operator import itemgetter

from colorama import Fore


def display_players(records):

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print(
        "--- DANH SÁCH NGƯỜI CHƠI ---"
    )

    for index, player in enumerate(
        records,
        start=1
    ):

        hp = player["hp"]

        if hp <= 0:
            status = "Đã gục ngã"

        elif hp < 50:
            status = "Nguy hiểm"

        elif hp < 100:
            status = "Ổn định"

        else:
            status = "Sung sức"

        print(
            f"{index}. Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {status}"
        )


def show_leaderboard(records):

    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print(
        "--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---"
    )

    ranking = sorted(
        records,
        key=lambda player: (
            player["level"],
            player["gold"],
            player["hp"]
        ),
        reverse=True
    )

    for index, player in enumerate(
        ranking,
        start=1
    ):

        print(
            f"{index}. "
            f"{player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )


def export_player_report(records):

    with open(
        "player_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for player in records:

            file.write(
                f"{player['player_id']} - "
                f"{player['name']}\n"
            )

    print(
        Fore.GREEN +
        "Xuất báo cáo thành công!"
    )