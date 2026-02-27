from nicegui import ui


@ui.page('/fahrenheit')
def fahrenheit_page():
    def calculate_fahrenheit(celsius):
        if type(celsius) is not float:
            return
        fahrenheit = (celsius * 1.8) + 32
        fahrenheit = round(fahrenheit, 1)
        result_label.text = f"Det blir: {fahrenheit}°F"


    ui.label("Skriv in temperatures i celsius")
    ui.number("Celsius",
            on_change= lambda e: calculate_fahrenheit(e.value))

    result_label = ui.label("Skriv in temperaturen")


@ui.page('/')
def home_page():
    ui.label("Välj vart du vill")
    ui.link("Celsius till Fahrenheit", fahrenheit_page)
    ui.link("Login sida", "/login/mikaelhasse")

@ui.page('/login/{name}')
def login_page(name):
    ui.label(f"Hej {name}!")

ui.run(native=True)