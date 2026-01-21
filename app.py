import webview

if __name__ == '__main__':
    # Create a standard webview window
    window = webview.create_window('Codecaines workouts fit over 40', 'https://www.codefreelance.net', fullscreen=True)
    webview.start()