from kivy.app import App
from kivy.uix.screenmanager import Screemanager, Screen
from kivy.uix.recyleview import RecycleView
from kivy.properties improt ObjectProperty
from kivy.clock import Clock

news = [
    {"title": "5 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "6 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "7 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "8 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "9 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "10 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "11 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "12 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "13 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "14 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."},
    {"title": "15 mortos em fuga", "descrição": "5 mortos fogem a nado", "detalhes": "2 homens e 3 mulheres fogem a nado..."}
]

class MainScreen(Screen):
    lista = ObjectProperty(None)

    def on_enter(self):
        Clock.schedule_once(lambda dt: self.carregar())

    def carregar(self):
        self.lista.data = []

        for item in news:
            news = {
                "text": f"{item["title"]}} \n {item["descrição"]}",
                    "on_release": lambda x=item:self.open_details(x)
            }
            self.lista.data.append(news)
    def open_details(self, new):
        screen_details = self.manager.get_screen('details')
        screen_details.atualizar(new)
        self.manager.current = 'details'


class DetailsScreen(Screen):
    titulo = ObjectProperty(None)
    descrição = ObjectProperty(None)

    def atualizar(self, new):
        self.titulo.text = new["title"]
        self.descrição.text = new["detalhes"]