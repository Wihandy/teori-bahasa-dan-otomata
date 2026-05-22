from engine import ChatbotEngine


class CoffeeFSM:
    def __init__(self):
        self.bot = ChatbotEngine()
        self.cart = []
        self.state = "START"

    def reset(self):
        self.cart = []
        self.state = "START"
        return "Pesanan sudah dibatalkan. Mau pesan apa lagi?"

    def add_orders(self, orders):
        for order in orders:
            self.cart.append(order)

    def get_cart_total(self):
        total = 0
        for order in self.cart:
            total += order["qty"] * order["price"]
        return total

    def show_cart(self):
        if not self.cart:
            return "Keranjang masih kosong."

        text = "🛒 Keranjang Anda:\n\n"
        total = 0

        for order in self.cart:
            subtotal = order["qty"] * order["price"]
            total += subtotal
            text += f"- {order['emoji']} {order['qty']}x {order['item'].title()} = Rp{subtotal:,}\n"

        text += f"\nTotal: Rp{total:,}"
        return text

    def checkout(self):
        if not self.cart:
            return "Keranjang masih kosong. Silakan pesan menu terlebih dahulu."

        self.state = "CHECKOUT"
        return self.show_cart() + "\n\nApakah pesanan sudah benar? Ketik **ya** untuk konfirmasi atau **batal**."

    def process_input(self, user_input):
        intent = self.bot.detect_intent(user_input)

        if self.state == "CHECKOUT":
            if intent == "YES":
                total = self.get_cart_total()
                self.cart = []
                self.state = "START"
                return f"✅ Pesanan berhasil dikonfirmasi. Total pembayaran Anda Rp{total:,}. Terima kasih!"

            if intent == "NO" or intent == "RESET":
                return self.reset()

        if intent == "SMALL_TALK":
            return "Halo! Selamat datang di Logic Coffee Shop ☕ Mau pesan apa hari ini?"

        if intent == "ASK_MENU":
            return self.bot.get_menu_text()

        if intent == "RESET":
            return self.reset()

        if intent == "EXIT":
            return "Terima kasih sudah berkunjung ke Logic Coffee Shop ☕"

        if intent == "CHECKOUT":
            return self.checkout()

        orders = self.bot.parse_orders(user_input)

        if orders:
            self.add_orders(orders)
            self.state = "ORDERING"

            response = "✅ Pesanan berhasil ditambahkan:\n\n"
            for order in orders:
                response += f"- {order['emoji']} {order['qty']}x {order['item'].title()}\n"

            response += "\nKetik **checkout** atau **bayar** jika ingin menyelesaikan pesanan."
            return response

        return "Maaf, saya belum memahami pesan Anda. Coba ketik **menu** atau contoh: `pesan 2 kopi dan 1 teh`."