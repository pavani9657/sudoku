from django import forms
from .models import Sudoku

class SudokuForm(forms.ModelForm):
    class Meta:
        model = Sudoku
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i in range(81):
            self.fields[f'cell_{i}'] = forms.IntegerField(
                min_value=1,
                max_value=9,
                required=False,
                widget=forms.NumberInput(attrs={
                    'class': 'cell',
                    'style': 'width:40px; height:40px; text-align:center;'
                })
            )