import os
import cv2
import easyocr


class OCREngine:
    def __init__(self):
        self.reader = easyocr.Reader(["en"], gpu=False)

    def resolve_captcha(self, raw_path):
        if not os.path.exists(raw_path):
            raise FileNotFoundError(f"Target image path missing: {raw_path}")

        img = cv2.imread(raw_path)
        img_large = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
        img_gray = cv2.cvtColor(img_large, cv2.COLOR_BGR2GRAY)

        processed_path = os.path.join("screenshots", "processed.png")
        cv2.imwrite(processed_path, img_gray)

        results = self.reader.readtext(processed_path, detail=0)
        if results:
            clean_str = "".join(results).replace(" ", "").strip()
            return "".join(e for e in clean_str if e.isalnum())
        return ""
