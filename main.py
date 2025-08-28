from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition

class BoasVindasScreen(Screen):
    pass

class ConteudoScreen(Screen):
    pass

class MeuApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition(duration=0.6))  
        sm.add_widget(BoasVindasScreen(name="boasvindas"))
        sm.add_widget(ConteudoScreen(name="conteudo"))
        return sm

if __name__ == "__main__":
    MeuApp().run()
