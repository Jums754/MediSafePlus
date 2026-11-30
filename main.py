from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from datetime import datetime

class MediSafeApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical', padding=20, spacing=10)
        root.add_widget(Label(text='MediSafePlus', font_size='28sp', bold=True, size_hint_y=0.15, color=(0.1,0.5,0.8,1)))
        root.add_widget(Label(text='Gestion des médicaments', size_hint_y=0.08))
        
        form = GridLayout(cols=2, spacing=10, size_hint_y=0.35)
        form.add_widget(Label(text='Nom:'))
        self.name_input = TextInput(hint_text='Ex: Paracétamol', multiline=False)
        form.add_widget(self.name_input)
        form.add_widget(Label(text='Dosage:'))
        self.dosage_input = TextInput(hint_text='Ex: 500mg', multiline=False)
        form.add_widget(self.dosage_input)
        form.add_widget(Label(text='Fréquence:'))
        self.freq_input = TextInput(hint_text='Ex: 2x/jour', multiline=False)
        form.add_widget(self.freq_input)
        root.add_widget(form)
        
        add_btn = Button(text='AJOUTER MÉDICAMENT', size_hint_y=0.12, background_color=(0.1,0.7,0.3,1))
        add_btn.bind(on_press=self.add_med)
        root.add_widget(add_btn)
        
        scroll = ScrollView(size_hint_y=0.4)
        self.grid = GridLayout(cols=1, size_hint_y=None, spacing=5)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        scroll.add_widget(self.grid)
        root.add_widget(scroll)
        return root
    
    def add_med(self, instance):
        name = self.name_input.text.strip()
        if not name: return
        card = Label(text=f"{name} - {self.dosage_input.text} - {self.freq_input.text}", size_hint_y=None, height=40, color=(0,0,0,1))
        self.grid.add_widget(card)
        self.name_input.text = ""

if __name__ == '__main__':
    MediSafeApp().run()
