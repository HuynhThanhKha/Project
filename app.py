# QUAN LY DIEM SINH VIEN - STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TẠO DATAFRAME CHỨA THÔNG TIN 10 SINH VIÊN

import pandas as pd

data = {
    "Ho_va_ten": [
        "Nguyen Van An",
        "Tran Thi Binh",
        "Le Van Cuong",
        "Pham Thi Dung",
        "Hoang Van Ha",
        "Vo Thi Lan",
        "Dang Van Minh",
        "Bui Van Nam",
        "Do Thi Phuc",
        "Nguyen Van Tuan"
    ],
    "Chuyen_can": [9, 8, 7, 10, 8, 7, 9, 6, 8, 10],
    "Giua_ky": [8, 7, 6, 9, 8, 6, 9, 5, 7, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 7, 10, 6, 8, 10]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Hiển thị bảng dữ liệu
print("BANG DU LIEU DIEM CUA 10 SINH VIEN:")
print(df.to_string(index=False))

# 2. TINH DIEM TONG KET
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# 3. XEP LOAI SINH VIEN

def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

print("\nBANG DIEM VA XEP LOAI SINH VIEN:")
print(df.to_string(index=False))

# 4. THONG KE

# a. Tinh diem tong ket trung binh cua lop
diem_trung_binh = df["Tong_ket"].mean()
print("\nDiem tong ket trung binh cua lop:",
      round(diem_trung_binh, 2))

# b. Tim sinh vien co diem tong ket cao nhat
diem_cao_nhat = df["Tong_ket"].max()
print("\nSinh vien co diem cao nhat:")
print(df[df["Tong_ket"] == diem_cao_nhat]
      [["Ho_va_ten", "Tong_ket"]].to_string(index=False))

# c. Tim sinh vien co diem tong ket thap nhat
diem_thap_nhat = df["Tong_ket"].min()
print("\nSinh vien co diem thap nhat:")
print(df[df["Tong_ket"] == diem_thap_nhat]
      [["Ho_va_ten", "Tong_ket"]].to_string(index=False))

# d. Dem so sinh vien dat (Tong ket >= 5)
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()
print("\nSo sinh vien dat:", so_sinh_vien_dat)

# 8. THONG TIN NGUOI TAO APP
st.divider()
st.caption("Người tạo ứng dụng: [Huynh Thanh Kha] | MSSV: [052206009824]")
