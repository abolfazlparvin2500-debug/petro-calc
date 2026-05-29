from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

# Background color
Window.clearcolor = get_color_from_hex('#F0F2F5')

class PetroCalcApp(App):
    def build(self):
        self.title = 'Petro Calculator'
        
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Title
        title_lbl = Label(text="Material Average Price Calculator", 
                          font_size=24, bold=True, color=(0,0,0,1), size_hint_y=0.1)
        main_layout.add_widget(title_lbl)
        
        # Grid Layout for materials (3 columns: Material Name, Bags, Price)
        grid = GridLayout(cols=3, spacing=10, size_hint_y=0.6)
        
        # Headers
        grid.add_widget(Label(text="Material", bold=True, color=(0,0,0,1)))
        grid.add_widget(Label(text="Bags", bold=True, color=(0,0,0,1)))
        grid.add_widget(Label(text="Price/Kg", bold=True, color=(0,0,0,1)))
        
        materials = ["f", "x", "h", "lld", "5510", "carbon"]
        self.inputs = {}
        
        for mat in materials:
            # Material Name
            grid.add_widget(Label(text=mat.upper(), bold=True, color=(0,0,0,1)))
            
            # Bags Input
            bags_input = TextInput(multiline=False, input_filter='float')
            # Price Input
            price_input = TextInput(multiline=False, input_filter='float')
            
            self.inputs[mat] = {'bags': bags_input, 'price': price_input}
            
            grid.add_widget(bags_input)
            grid.add_widget(price_input)
            
        main_layout.add_widget(grid)
        
        # Calculate Button
        calc_btn = Button(text="CALCULATE", size_hint_y=0.1, 
                          background_color=get_color_from_hex('#007BFF'), color=(1,1,1,1))
        calc_btn.bind(on_press=self.calculate)
        main_layout.add_widget(calc_btn)
        
        # Result Label
        self.result_lbl = Label(text="Results will be shown here", 
                                color=(0,0,0,1), size_hint_y=0.2)
        main_layout.add_widget(self.result_lbl)
        
        return main_layout

    def calculate(self, instance):
        total_weight = 0
        total_cost = 0
        
        for mat, data in self.inputs.items():
            b_text = data['bags'].text
            p_text = data['price'].text
            
            if b_text and p_text:
                try:
                    bags = float(b_text)
                    price = float(p_text)
                    weight = bags * 25  # Each bag is 25kg
                    cost = weight * price
                    
                    total_weight += weight
                    total_cost += cost
                except ValueError:
                    pass
                    
        if total_weight > 0:
            avg = total_cost / total_weight
            self.result_lbl.text = f"Total Weight: {total_weight:,.2f} Kg\nAverage Price: {avg:,.2f}"
        else:
            self.result_lbl.text = "Please enter valid numbers!"

if __name__ == '__main__':
    PetroCalcApp().run()
  
