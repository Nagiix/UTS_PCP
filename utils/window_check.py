import pygetwindow as gw

def is_ppt_active():
    try:
        window = gw.getActiveWindow()
        if not window:
            return False

        title = window.title.lower()

        # STRICT matching
        return "powerpoint" in title

    except:
        print(title)
        return False