from datetime import date
import calendar


def parse_birth_date(date_text: str) -> date:
    """แปลงข้อความวันเกิด (วัน/เดือน/ปี) เป็นออบเจ็กต์ date รองรับทั้ง พ.ศ. และ ค.ศ."""
    normalized = date_text.strip().replace("-", "/")
    parts = normalized.split("/")
    if len(parts) != 3:
        raise ValueError("รูปแบบวันที่ไม่ถูกต้อง กรุณากรอกเป็น วัน/เดือน/ปี เช่น 15/08/2543")

    try:
        day, month, year = (int(part) for part in parts)
    except ValueError as exc:
        raise ValueError("วัน เดือน และปี ต้องเป็นตัวเลขเท่านั้น") from exc

    # แปลงปี พ.ศ. เป็น ค.ศ. อัตโนมัติ (กรณีกรอกปีตั้งแต่ 2400 ขึ้นไป)
    if year >= 2400:
        year -= 543

    return date(year, month, day)


def calculate_age(birth_date: date, today: date | None = None) -> tuple[int, int, int]:
    """คำนวณอายุเป็น (ปี, เดือน, วัน) จากวันเกิดถึงวันที่กำหนด (ค่าเริ่มต้นคือวันนี้)"""
    if today is None:
        today = date.today()

    if birth_date > today:
        raise ValueError("วันเกิดต้องไม่เกินวันที่ปัจจุบัน")

    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        months -= 1
        # หาจำนวนวันของเดือนก่อนหน้า และจำกัดวันเกิดไม่ให้เกินวันสุดท้ายของเดือนนั้น (เช่น 31 กับ ก.พ.)
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month > 1 else today.year - 1
        prev_month_days = calendar.monthrange(prev_year, prev_month)[1]
        anchor_day = min(birth_date.day, prev_month_days)
        days = prev_month_days - anchor_day + today.day

    if months < 0:
        years -= 1
        months += 12

    return years, months, days


def main() -> None:
    print("=== โปรแกรมคำนวณอายุ ===")
    print("กรอกวันเกิดในรูปแบบ วัน/เดือน/ปี (รองรับทั้ง พ.ศ. และ ค.ศ. เช่น 15/08/2543 หรือ 15/08/2000)")

    while True:
        user_input = input("วันเกิดของคุณ: ").strip()
        try:
            birth_date = parse_birth_date(user_input)
            years, months, days = calculate_age(birth_date)
            break
        except ValueError as err:
            print(f"ข้อผิดพลาด: {err} กรุณาลองใหม่อีกครั้ง\n")

    print(f"\nวันเกิด (ค.ศ.): {birth_date.strftime('%d/%m/%Y')}")
    print(f"อายุของคุณคือ: {years} ปี {months} เดือน {days} วัน")


if __name__ == "__main__":
    main()
