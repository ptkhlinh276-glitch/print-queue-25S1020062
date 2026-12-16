GIA_TRANG = 600
TRANG_TOI_DA = 20 
giay_con = 30 
 
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi 
 
 
def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True 
 
 
def xem_hang_doi():
    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. Mã SV: {lenh['ma_sv']} | Số trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang
 
 
def in_tiep():
    global giay_con
    if not hang_doi or giay_con < hang_doi[0]["so_trang"]:
        return -1
    lenh = hang_doi.pop(0)
    giay_con -= lenh["so_trang"]
    return lenh["so_trang"] * GIA_TRANG
 
 
if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("In khi hàng đợi trống:", in_tiep())                        # -1

    gui_lenh_in("SV01", 15)
    gui_lenh_in("SV02", 20)
    print("Tổng số trang ban đầu:", xem_hang_doi())                   # 35

    print("In lệnh đầu SV01 (15 * 600):", in_tiep())                  # 9000
    print("Giấy còn sau lần in 1:", giay_con)                         # 15

    print("In lệnh tiếp SV02 (20 trang > 15 tờ):", in_tiep())         # -1
    print("Giấy còn giữ nguyên:", giay_con)                           # 15
    print("Tổng số trang còn chờ giữ nguyên:", xem_hang_doi())        # 20
    print("SV01 gửi lại sau khi đã in xong:", gui_lenh_in("SV01", 5)) # True