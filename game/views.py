from django.shortcuts import render
from .models import Sudoku
from .forms import SudokuForm

def sudoku_view(request):
    sudoku = Sudoku.objects.first()
    form = SudokuForm(request.POST or None)

    cells = []
    for i, value in enumerate(sudoku.puzzle):
        if value == '0':
            cells.append(('input', form[f'cell_{i}']))
        else:
            cells.append(('fixed', value))

    if request.method == 'POST' and form.is_valid():
        user = ""
        for i in range(81):
            v = form.cleaned_data.get(f'cell_{i}')
            user += str(v) if v else '0'

        result = "Correct!" if user == sudoku.solution else "Wrong!"
        return render(request, 'game/result.html', {'result': result})

    return render(request, 'game/sudoku.html', {'cells': cells})