import flet as ft

def main(page: ft.Page):
    page.title = "traductor de citas"

    translations = {
        "Ingles": "The only way to get what you want in this world is through hard work",
        "espanol":  "La única forma de conseguir lo que quieres en este mundo es con trabajo duro",
        "Frances": "La seule façon d'obtenir ce que l'on veut dans ce monde, c'est par le travail."
    }

    quote_text = ft.Text(
        value=translations["Ingles"],
        size=24,
        italic=True,
    )

    def change_language(e):
        selected_lang = radio_group.value
        quote_text.value = translations[selected_lang]
        page.update()

    radio_group = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="Ingles", label="Ingles (Original)"),
            ft.Radio(value="espanol", label="espanol"),
            ft.Radio(value="Frances", label="Frances"),
        ]),
        value="Ingles",
        on_change=change_language
    )

    page.add(
        ft.Column(
            [
                ft.Text("Traductor de citas", size=30),
                ft.Divider(),
                quote_text,
                ft.Divider(),
                ft.Text("Elige el idioma que tu quieras:", size=18),
                radio_group,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)