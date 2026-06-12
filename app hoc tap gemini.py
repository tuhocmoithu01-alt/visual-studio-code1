import cv2
import google.generativeai as genai
import os

from PIL import Image

from tkinter import (
    Tk,
    Button,
    Text,
    END,
    filedialog
)

# =====================================================
# API KEY
# =====================================================
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise Exception(
        "Khong tim thay bien moi truong GEMINI_API_KEY"
    )

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(
    api_key=API_KEY
)
# =====================================================
# PROMPT
# ========a=============================================

PROMPT = """
Bạn là giáo viên tiếng Anh cho người Việt mất gốc.

Hãy phân tích bài tập trong ảnh theo cấu trúc:

1. TỪ VỰNG
- Từ
- IPA
- Nghĩa

2. DỊCH CÂU
- Giữ nguyên chỗ trống _____

3. PHÂN TÍCH CHỖ TRỐNG
- Cần điền loại từ gì
- Vì sao

4. GỢI Ý
- Gợi ý bằng tiếng Việt
- Không đưa đáp án ngay

5. ĐÁP ÁN

6. DỊCH HOÀN CHỈNH

7. TẠO THÊM 3 CÂU TƯƠNG TỰ
"""

# =====================================================
# HÀM PHÂN TÍCH ẢNH
# =====================================================

def analyze_image(image_path):

    try:

        img = Image.open(image_path)

        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash"
        )

        response = model.generate_content(
            [PROMPT, img]
        )

        return response.text

    except Exception as e:

        return f"Loi:\n\n{str(e)}"

# =====================================================
# CHỤP CAMERA
# =====================================================

def open_camera_and_analyze():

    text_box.delete("1.0", END)
    text_box.insert(END, "Dang mo camera...\n")

    root.update()

    cam = cv2.VideoCapture(0)

    if not cam.isOpened():

        text_box.insert(
            END,
            "\nKhong mo duoc camera.\n"
        )

        return

    img_name = "baitap_chup.png"

    while True:

        ret, frame = cam.read()

        if not ret:
            break

        cv2.putText(
            frame,
            "SPACE = Capture | ESC = Exit",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "Camera",
            frame
        )

        key = cv2.waitKey(1)

        if key == 27:

            cam.release()
            cv2.destroyAllWindows()
            return

        elif key == 32:

            cv2.imwrite(
                img_name,
                frame
            )

            break

    cam.release()
    cv2.destroyAllWindows()

    text_box.delete("1.0", END)
    text_box.insert(
        END,
        "Dang phan tich...\n"
    )

    root.update()

    result = analyze_image(img_name)

    text_box.delete("1.0", END)
    text_box.insert(
        END,
        result
    )

    try:
        os.remove(img_name)
    except:
        pass

# =====================================================
# MỞ ẢNH TỪ MÁY
# =====================================================

def open_file_and_analyze():

    file_path = filedialog.askopenfilename(
        title="Chon anh",
        filetypes=[
            (
                "Image Files",
                "*.png *.jpg *.jpeg *.bmp"
            )
        ]
    )

    if not file_path:
        return

    text_box.delete("1.0", END)
    text_box.insert(
        END,
        "Dang phan tich...\n"
    )

    root.update()

    result = analyze_image(file_path)

    text_box.delete("1.0", END)
    text_box.insert(
        END,
        result
    )

# =====================================================
# GUI
# =====================================================

root = Tk()

root.title(
    "Hoc Tieng Anh Bang Gemini"
)

root.geometry(
    "900x700"
)

btn_camera = Button(
    root,
    text="CHUP ANH BANG CAMERA",
    font=("Arial", 14, "bold"),
    command=open_camera_and_analyze
)

btn_camera.pack(
    pady=10
)

btn_file = Button(
    root,
    text="MO ANH TU MAY TINH",
    font=("Arial", 14, "bold"),
    command=open_file_and_analyze
)

btn_file.pack(
    pady=10
)

text_box = Text(
    root,
    font=("Arial", 12),
    wrap="word",
    padx=15,
    pady=15
)

text_box.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)

text_box.insert(
    END,
    "San sang hoc tieng Anh.\n"
)

root.mainloop()