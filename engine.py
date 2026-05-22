import re


class ChatbotEngine:
    def __init__(self):
        self.judul = "Logic Coffee Shop"

        self.menu_data = {
            "kopi": {
                "price": 15000,
                "emoji": "☕",
                "desc": "Kopi hitam klasik"
            },
            "latte": {
                "price": 20000,
                "emoji": "🥛",
                "desc": "Espresso dengan susu steamed"
            },
            "teh": {
                "price": 10000,
                "emoji": "🍵",
                "desc": "Teh melati hangat"
            },
            "espresso": {
                "price": 18000,
                "emoji": "⚡",
                "desc": "Shot kopi murni pekat"
            }
        }

        self.menu_pattern = re.compile(
            r"\b(" + "|".join(self.menu_data.keys()) + r")\b"
        )

        self._re_split = re.compile(
            r"\s*(?:,|;|\bdan\b|\blalu\b|\bsama\b|\bserta\b|\bterus\b|\bjuga\b|\btambahkan\b)\s*"
        )

    def detect_intent(self, text):
        text = text.lower()

        if re.search(r"\b(ulang|reset|batal semua)\b", text):
            return "RESET"

        if re.search(r"\b(hi|hello|hai|halo)\b", text):
            return "SMALL_TALK"

        if re.search(r"\b(exit|bye|keluar)\b", text):
            return "EXIT"

        if re.search(r"\b(menu|daftar|apa saja|jual|spesial)\b", text):
            return "ASK_MENU"

        if re.search(r"\b(selesai|bayar|checkout|cukup)\b", text):
            return "CHECKOUT"

        if re.search(r"\b(y|ya|iya|oke|betul|siap|baik)\b", text):
            return "YES"

        if re.search(r"\b(tidak|enggak|nggak|batal|no|salah)\b", text):
            return "NO"

        return "UNKNOWN"

    def _parse_single_segment(self, text):
        text = text.lower().strip()

        match = self.menu_pattern.search(text)
        if not match:
            return None

        item_key = match.group(1)

        qty_match = re.search(r"\b\d+\b", text)
        qty = int(qty_match.group()) if qty_match else 1

        return {
            "item": item_key,
            "qty": qty,
            "price": self.menu_data[item_key]["price"],
            "emoji": self.menu_data[item_key]["emoji"]
        }

    def parse_orders(self, full_text):
        segments = re.split(self._re_split, full_text)

        found_orders = []
        for segment in segments:
            order = self._parse_single_segment(segment)
            if order:
                found_orders.append(order)

        return found_orders

    def get_menu_text(self):
        text = "📋 Daftar Menu Logic Coffee Shop:\n\n"

        for item, info in self.menu_data.items():
            text += f"- {info['emoji']} {item.title()} : Rp{info['price']:,} ({info['desc']})\n"

        return text