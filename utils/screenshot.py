import os
from datetime import datetime

def take_screenshot(driver, name_prefix="fail"):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs("screenshots", exist_ok=True)
    path = os.path.join("screenshots", f"{name_prefix}_{ts}.png")
    driver.save_screenshot(path)
    print(f"[!] Screenshot saved: {path}")
    return path
