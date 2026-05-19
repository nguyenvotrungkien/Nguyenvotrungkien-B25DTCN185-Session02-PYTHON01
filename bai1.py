
print("=== EMERGENCY TRIAGE SYSTEM ===")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
# nếu nhịp tim lớn hơn 120 phân loại đỏ
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
# nếu nhịp tim lớn hơn 100 phân loại  vàng
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
# nếu nhịp tim nhỏ hơn 60 phân loại xanh dương
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
# các trường hợp còn lại sẽ là xanh lá
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
print("Triage process completed.")
# giải thích:
# chương trình này đang chạy if elif else luồng chạy sẽ chạy từ trên xuống dưới nếu gặp điều kiện đúng thì điều kiện dưới sẽ bị bỏ qua
# vì vậy em đã sửa cho đúng thứ tự điều kiện nào nguy hiểm thì phải đặt trước 