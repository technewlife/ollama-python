"""Vẽ một ảnh hóa đơn mẫu (dữ liệu bịa cho cửa hàng demo MiniShop) để thử cho AI đọc ảnh."""
from PIL import Image, ImageDraw, ImageFont

im = Image.new("RGB", (900, 700), "#ffffff")
d = ImageDraw.Draw(im)
dam = ImageFont.truetype("arialbd.ttf", 44)
chu = ImageFont.truetype("arial.ttf", 34)
d.text((450, 60), "MINISHOP", font=dam, fill="#111", anchor="mm")
d.text((450, 115), "HÓA ĐƠN BÁN HÀNG", font=chu, fill="#111", anchor="mm")
d.text((60, 170), "Ngày: 12/02/2027", font=chu, fill="#111")
d.line((60, 225, 840, 225), fill="#111", width=2)
for i, (ten, sl, tien) in enumerate([("Áo thun", 2, "180.000"), ("Quần jean", 1, "350.000"), ("Mũ lưỡi trai", 3, "210.000")]):
    y = 255 + i * 70
    d.text((60, y), ten, font=chu, fill="#111")
    d.text((520, y), f"x {sl}", font=chu, fill="#111")
    d.text((840, y), tien, font=chu, fill="#111", anchor="ra")
d.line((60, 480, 840, 480), fill="#111", width=2)
d.text((60, 510), "TỔNG CỘNG", font=dam, fill="#111")
d.text((840, 510), "740.000 đ", font=dam, fill="#111", anchor="ra")
d.text((450, 630), "Cảm ơn quý khách!", font=chu, fill="#111", anchor="mm")
im.save("hoa_don.png")
