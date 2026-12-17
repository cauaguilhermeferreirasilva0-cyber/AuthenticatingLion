from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.screenmanager import Screen
from kivy.network.urlrequest import UrlRequest
import json

KV = r'''
ScreenManager:
    LoginScreen:
    HomeScreen:

<LoginScreen>:
    name: "login"
    BoxLayout:
        orientation: "vertical"
        padding: "28dp"
        spacing: "14dp"
        Label:
            text: "AUTHENTICATING LION"
            font_size: "25sp"
            bold: True
        Label:
            text: "Autenticação e atualizações"
        TextInput:
            id: email
            hint_text: "E-mail"
            multiline: False
        TextInput:
            id: password
            hint_text: "Senha"
            password: True
            multiline: False
        Button:
            text: "Entrar"
            size_hint_y: None
            height: "50dp"
            on_release: root.login(email.text, password.text)
        Button:
            text: "Criar uma conta"
            size_hint_y: None
            height: "50dp"
            on_release: root.status = "Cadastro por e-mail será conectado à API"
        Label:
            text: root.status
            color: 1, .3, .3, 1

<HomeScreen>:
    name: "home"
    BoxLayout:
        orientation: "vertical"
        padding: "22dp"
        spacing: "12dp"
        Label:
            text: "Meus projetos"
            font_size: "23sp"
            bold: True
        Label:
            text: root.status
        Button:
            text: "Consultar atualizações"
            size_hint_y: None
            height: "52dp"
            on_release: root.check_updates()
        Button:
            text: "Publicar atualização"
            size_hint_y: None
            height: "52dp"
            on_release: root.status = "Publicação exige um pacote .upd ou .upd-add"
        Button:
            text: "Sair"
            size_hint_y: None
            height: "52dp"
            on_release: app.root.current = "login"

'''

class LoginScreen(Screen):
    status = StringProperty("")
    def login(self, email, password):
        if not email or not password:
            self.status = "Informe e-mail e senha"
            return
        self.manager.current = "home"

class HomeScreen(Screen):
    status = StringProperty("Nenhum projeto carregado")
    def check_updates(self):
        self.status = "Configure a URL HTTPS da API para consultar atualizações"

class AuthenticatingLionApp(App):
    def build(self):
        return Builder.load_string(KV)

if __name__ == "__main__":
    AuthenticatingLionApp().run()
