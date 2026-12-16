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
    pass 
 
 
if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("Gửi SV01 (15 trang):", gui_lenh_in("SV01", 15))           # True
    print("Gửi SV01 trùng lệnh:", gui_lenh_in("SV01", 5))            # False
    print("Gửi SV02 (0 trang):", gui_lenh_in("SV02", 0))             # False
    print("Gửi SV02 (25 trang > tối đa):", gui_lenh_in("SV02", 25))  # False
    print("Gửi SV02 (20 trang):", gui_lenh_in("SV02", 20))           # True