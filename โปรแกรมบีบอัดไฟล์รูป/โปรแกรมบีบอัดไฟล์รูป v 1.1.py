from concurrent.futures import ThreadPoolExecutor, as_completed
import os
import sys
import threading
import time
from tkinter import filedialog
import customtkinter as ctk
from PIL import Image, ImageOps
import pillow_heif

pillow_heif.register_heif_opener()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def _resource_path(filename):
  base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
  return os.path.join(base, filename)


class ImageCompressorApp(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.title("Image Compressor v2.0")
    self.geometry("660x600")

    icon_path = _resource_path("app_icon.ico")
    if os.path.exists(icon_path):
      try:
        self.iconbitmap(icon_path)
      except Exception:
        pass

    self.selected_files = []
    self.output_dir = ""

    # 1. ส่วนเลือกไฟล์รูปภาพ
    self.file_label = ctk.CTkLabel(
        self, text="เลือกรูปภาพที่ต้องการบีบอัด (เลือกได้หลายไฟล์พร้อมกัน):"
    )
    self.file_label.pack(pady=(15, 3))

    self.file_frame = ctk.CTkFrame(self)
    self.file_frame.pack(pady=5, padx=40, fill="x")

    self.file_entry = ctk.CTkEntry(
        self.file_frame,
        width=380,
        placeholder_text="ยังไม่ได้เลือกไฟล์รูปภาพ...",
    )
    self.file_entry.pack(side="left", padx=(12, 8), pady=10)

    self.browse_files_btn = ctk.CTkButton(
        self.file_frame,
        text="เลือกรูปภาพ",
        width=130,
        command=self.browse_images,
    )
    self.browse_files_btn.pack(side="right", padx=12, pady=10)

    # 2. ส่วนเลือกโฟลเดอร์ปลายทาง (ไม่เลือก = เซฟไว้โฟลเดอร์เดียวกับต้นฉบับ)
    self.dir_frame = ctk.CTkFrame(self)
    self.dir_frame.pack(pady=6, padx=40, fill="x")

    self.dir_entry = ctk.CTkEntry(
        self.dir_frame,
        width=380,
        placeholder_text="ปลายทาง: โฟลเดอร์เดียวกับไฟล์ต้นฉบับ (หรือกดเลือก)",
    )
    self.dir_entry.pack(side="left", padx=(12, 8), pady=10)

    self.browse_dir_btn = ctk.CTkButton(
        self.dir_frame,
        text="เลือกโฟลเดอร์",
        width=130,
        command=self.browse_output_dir,
    )
    self.browse_dir_btn.pack(side="right", padx=12, pady=10)

    # 3. ส่วนเลือกระดับการบีบอัด, รูปแบบไฟล์ปลายทาง และขนาดภาพสูงสุด
    self.options_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.options_frame.pack(pady=(10, 2))

    self.quality_col = ctk.CTkFrame(self.options_frame, fg_color="transparent")
    self.quality_col.pack(side="left", padx=8)

    ctk.CTkLabel(self.quality_col, text="ระดับการบีบอัด:").pack(pady=(0, 2))
    self.quality_choice = ctk.CTkOptionMenu(
        self.quality_col,
        values=[
            "มาตรฐาน (Quality 55)",
            "คมชัดสูง (Quality 80)",
            "ขนาดเล็กสุด (Quality 30)",
        ],
        width=185,
    )
    self.quality_choice.set("มาตรฐาน (Quality 55)")
    self.quality_choice.pack()

    self.format_col = ctk.CTkFrame(self.options_frame, fg_color="transparent")
    self.format_col.pack(side="left", padx=8)

    ctk.CTkLabel(self.format_col, text="แปลงนามสกุลไฟล์:").pack(pady=(0, 2))
    self.format_choice = ctk.CTkOptionMenu(
        self.format_col,
        values=[
            "คงนามสกุลเดิม",
            "แปลงเป็น .JPG",
            "แปลงเป็น .PNG",
            "แปลงเป็น .WEBP",
            "แปลงเป็น .BMP",
            "แปลงเป็น .ICO",
        ],
        width=165,
    )
    self.format_choice.set("คงนามสกุลเดิม")
    self.format_choice.pack()

    self.resize_col = ctk.CTkFrame(self.options_frame, fg_color="transparent")
    self.resize_col.pack(side="left", padx=8)

    ctk.CTkLabel(self.resize_col, text="ย่อขนาดภาพ (สูงสุด):").pack(pady=(0, 2))
    self.resize_choice = ctk.CTkOptionMenu(
        self.resize_col,
        values=[
            "1920px (Full HD)",
            "1280px (เว็บ/ส่งไลน์)",
            "800px (เล็กพิเศษ)",
            "ขนาดเดิม (ไม่ย่อ)",
        ],
        width=175,
    )
    self.resize_choice.set("1920px (Full HD)")
    self.resize_choice.pack()

    # 4. ปุ่มเริ่มบีบอัด
    self.start_btn = ctk.CTkButton(
        self,
        text="เริ่มบีบอัดรูปภาพ",
        command=self.start_compress_thread,
        height=38,
        width=200,
    )
    self.start_btn.pack(pady=12)

    # 5. แถบความคืบหน้าและกล่อง Log
    self.progress_bar = ctk.CTkProgressBar(self, width=560)
    self.progress_bar.set(0)
    self.progress_bar.pack(pady=(0, 8))

    self.log_box = ctk.CTkTextbox(self, width=580, height=220)
    self.log_box.pack(pady=6)
    self.log(
        "พร้อมทำงาน... กดปุ่ม 'เลือกรูปภาพ' เพื่อเริ่มบีบอัด"
        " | Version 2.0 | Credit: jack0644"
    )

  def log(self, message):
    self.after(0, self._append_log, message)

  def _append_log(self, message):
    self.log_box.insert("end", message + "\n")
    self.log_box.see("end")

  def set_progress(self, value):
    self.after(0, self.progress_bar.set, value)

  def reset_button(self):
    self.after(
        0,
        lambda: self.start_btn.configure(
            state="normal", text="เริ่มบีบอัดรูปภาพ"
        ),
    )

  def browse_images(self):
    files = filedialog.askopenfilenames(
        title="เลือกรูปภาพที่ต้องการบีบอัด",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.webp *.heic *.heif *.bmp"),
            ("All files", "*.*"),
        ],
    )
    if files:
      self.selected_files = list(files)
      self.file_entry.delete(0, "end")
      if len(self.selected_files) == 1:
        self.file_entry.insert(0, self.selected_files[0])
      else:
        self.file_entry.insert(
            0, f"เลือกแล้ว {len(self.selected_files)} ไฟล์"
        )
      self.log(f"[+] เลือกรูปภาพทั้งหมด {len(self.selected_files)} ไฟล์")

  def browse_output_dir(self):
    folder = filedialog.askdirectory(title="เลือกโฟลเดอร์สำหรับบันทึกไฟล์ที่บีบอัด")
    if folder:
      self.output_dir = os.path.normpath(folder)
      self.dir_entry.delete(0, "end")
      self.dir_entry.insert(0, self.output_dir)
      self.log(f"[+] ตั้งค่าโฟลเดอร์ปลายทาง: {self.output_dir}")

  def start_compress_thread(self):
    # เผื่อกรณีผู้ใช้พิมพ์ path ไฟล์เดี่ยวลงในช่องเอง
    if not self.selected_files:
      manual_path = self.file_entry.get().strip()
      if manual_path and os.path.isfile(manual_path):
        self.selected_files = [manual_path]
      else:
        self.log("[!] กรุณากด 'เลือกรูปภาพ' ก่อนครับ")
        return

    out_dir = self.dir_entry.get().strip()
    if out_dir and not os.path.isdir(out_dir):
      self.log("[!] ไม่พบโฟลเดอร์ปลายทางที่ระบุ")
      return

    quality_map = {
        "มาตรฐาน (Quality 55)": 55,
        "คมชัดสูง (Quality 80)": 80,
        "ขนาดเล็กสุด (Quality 30)": 30,
    }
    quality_val = quality_map.get(self.quality_choice.get(), 55)

    format_map = {
        "คงนามสกุลเดิม": None,
        "แปลงเป็น .JPG": ".jpg",
        "แปลงเป็น .PNG": ".png",
        "แปลงเป็น .WEBP": ".webp",
        "แปลงเป็น .BMP": ".bmp",
        "แปลงเป็น .ICO": ".ico",
    }
    target_ext = format_map.get(self.format_choice.get())

    resize_map = {
        "1920px (Full HD)": 1920,
        "1280px (เว็บ/ส่งไลน์)": 1280,
        "800px (เล็กพิเศษ)": 800,
        "ขนาดเดิม (ไม่ย่อ)": None,
    }
    max_size = resize_map.get(self.resize_choice.get())

    self.start_btn.configure(state="disabled", text="กำลังประมวลผล...")
    self.set_progress(0)

    t = threading.Thread(
        target=self.compress_images,
        args=(
            list(self.selected_files),
            out_dir,
            quality_val,
            target_ext,
            max_size,
        ),
        daemon=True,
    )
    t.start()

  def _process_single_file(
      self, input_path, custom_out_dir, quality_val, target_ext, max_size
  ):
    t0 = time.perf_counter()
    folder, file_name = os.path.split(input_path)
    file_title, file_ext = os.path.splitext(file_name)
    out_ext = target_ext if target_ext else file_ext.lower()

    target_folder = custom_out_dir if custom_out_dir else folder
    suffix = "_converted" if target_ext else "_compressed"
    output_path = os.path.join(target_folder, f"{file_title}{suffix}{out_ext}")

    original_bytes = os.path.getsize(input_path)
    original_mb = original_bytes / (1024 * 1024)

    with Image.open(input_path) as img:
      img = ImageOps.exif_transpose(img)

      if max_size and max(img.size) > max_size:
        img.thumbnail((max_size, max_size), Image.Resampling.BILINEAR)

      if out_ext in [".jpg", ".jpeg"]:
        if img.mode != "RGB":
          img = img.convert("RGB")
        img.save(output_path, "JPEG", quality=quality_val, subsampling=2)
      elif out_ext == ".png":
        if img.mode not in ("RGB", "RGBA"):
          img = img.convert("RGBA")
        img.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(
            output_path, "PNG", compress_level=6
        )
      elif out_ext == ".webp":
        img.save(output_path, "WEBP", quality=quality_val, method=3)
      elif out_ext in [".heic", ".heif"]:
        img.save(output_path, "HEIF", quality=quality_val)
      elif out_ext == ".bmp":
        if img.mode != "RGB":
          img = img.convert("RGB")
        img.save(output_path, "BMP")
      elif out_ext == ".ico":
        if img.mode != "RGBA":
          img = img.convert("RGBA")
        img.save(
            output_path,
            "ICO",
            sizes=[
                (256, 256),
                (128, 128),
                (64, 64),
                (48, 48),
                (32, 32),
                (16, 16),
            ],
        )
      else:
        img.save(output_path)

    new_bytes = os.path.getsize(output_path)
    new_mb = new_bytes / (1024 * 1024)
    reduced = (
        ((original_bytes - new_bytes) / original_bytes) * 100
        if original_bytes > 0
        else 0.0
    )
    elapsed = time.perf_counter() - t0
    return (
        file_name,
        f"{file_title}{suffix}{out_ext}",
        original_mb,
        new_mb,
        reduced,
        elapsed,
    )

  def compress_images(
      self, file_list, custom_out_dir, quality_val, target_ext, max_size
  ):
    total_start = time.perf_counter()
    total_files = len(file_list)
    success_count = 0
    done_count = 0
    workers = min(4, os.cpu_count() or 2, total_files)
    mode_text = f"แปลงเป็น {target_ext}" if target_ext else "คงนามสกุลเดิม"
    size_text = f"Max {max_size}px" if max_size else "ขนาดเดิม"
    self.log(
        f"[*] เริ่มประมวลผล {total_files} ไฟล์ (Quality={quality_val},"
        f" {mode_text}, {size_text}, Workers={workers})..."
    )

    with ThreadPoolExecutor(max_workers=workers) as executor:
      future_map = {
          executor.submit(
              self._process_single_file,
              path,
              custom_out_dir,
              quality_val,
              target_ext,
              max_size,
          ): path
          for path in file_list
      }

      for future in as_completed(future_map):
        done_count += 1
        input_path = future_map[future]
        file_name = os.path.basename(input_path)
        try:
          (
              src_name,
              dst_name,
              original_mb,
              new_mb,
              reduced,
              elapsed,
          ) = future.result()
          self.log(
              f"[{done_count}/{total_files}] {src_name} -> {dst_name}:"
              f" {original_mb:.2f} MB -> {new_mb:.2f} MB (ลดลง {reduced:.1f}%,"
              f" ใช้เวลา {elapsed:.2f}s)"
          )
          success_count += 1
        except Exception as e:
          self.log(f"[ERROR] {file_name}: {e}")

        self.set_progress(done_count / total_files)

    total_elapsed = time.perf_counter() - total_start
    self.log(
        f"[+] เสร็จสิ้น! สำเร็จ {success_count}/{total_files} ไฟล์"
        f" (รวม {total_elapsed:.2f}s)"
    )
    self.reset_button()


if __name__ == "__main__":
  app = ImageCompressorApp()
  app.mainloop()
