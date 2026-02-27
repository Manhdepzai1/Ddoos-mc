from minecraft.networking.connection import Connection
from minecraft.networking.packets import clientbound
import sys

print("=== TOOL BOT MINECRAFT ===")

ip = input("Nhập IP server: ")
username = input("Nhập tên bot: ")

try:
    print("Đang kết nối tới server...")
    connection = Connection(ip, username=username)

    def handle_join(packet):
        print("✅ Vào server thành công!")
        connection.disconnect()

    connection.register_packet_listener(
        handle_join,
        clientbound.play.JoinGamePacket
    )

    connection.connect()

except Exception as e:
    print("❌ Không vào được server!")
    print("Lỗi:", e)
