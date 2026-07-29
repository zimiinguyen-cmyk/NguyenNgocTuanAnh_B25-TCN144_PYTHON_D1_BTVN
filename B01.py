raw_cart = [
    {"id": "SP1", "ten": " Áo sơ mi nam ", "gia": 150000, "sl": 2, "danh_muc": "Thời trang"},
    {"id": "SP2", "ten": "Quần tây ", "gia": 250000, "sl": 1, "danh_muc": "Thời trang"},
    {"id": "SP3", "ten": " Giày thể thao ", "gia": 450000, "sl": 1, "danh_muc": "Giày dép"},
    {"id": "SP4", "ten": "Tất cổ ngắn ", "gia": 30000, "sl": 5, "danh_muc": "Phụ kiện"}
]

for sp in raw_cart:
    sp["ten"] = sp["ten"].strip()
    sp["tong_tien"] = sp["gia"] * sp["sl"]

raw_cart.append({
    "id": "SP5",
    "ten": "Áo khoác",
    "gia": 320000,
    "sl": 1,
    "danh_muc": "Thời trang",
    "tong_tien": 320000
})

raw_cart = [sp for sp in raw_cart if sp["id"] != "SP4"]

for sp in raw_cart:
    print(sp)