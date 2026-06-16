from django.db import models

class Sudoku(models.Model):
    puzzle = models.CharField(max_length=81)
    solution = models.CharField(max_length=81)

    def __str__(self):
        return self.puzzle