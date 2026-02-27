from nicegui import ui

radios = [ui.radio(['A', 'B']), ui.radio(['A', 'B'])]

def check():
    for radio in radios:
        if radio.value == "A":
            radio.classes("text-red")
        else:
            radio.classes("text-green")

ui.button('Submit', on_click=lambda e: check())

ui.run(native=True)