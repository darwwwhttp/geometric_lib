# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a

# Общее описание решения
Данный проект содержит функции для работы с:
- кругами (вычисление площади, длины окружности);
- квадратами ( вычисление площади, периметра).

## Функции

### 1. Функция circle.area(r)
Вычисляет площадь окружности.
* Параметры: 'r' (int/float) — радиус окружности.
* Пример вызова:
```python
import circle
circle.area(5)
```

### 2. Функция circle.perimeter(r)
Вычисляет длину окружности.
* Параметры: 'r' (int/float) — радиус окружности.
* Пример вызова:
```python
import circle
circle.perimeter(5)
```

### 3. Функция square.area(a)
Вычисляет площадь квадрата.
* Параметры: 'a' (int/float) — длина стороны квадрата.
* Пример вызова:
```python
import square
square.area(5)
```

### 4. Функция square.perimeter(a)
Вычисляет периметр квадрата.
* Параметры: 'a' (int/float) — длина стороны квадрата.
* Пример вызова:
```python
import square
square.perimeter(5)
```

## История изменения проекта
- f380bb5: add new file - добавлен новый файл rectangle.py
- e3a9850: fix error - исправлена ошибка в вычислении площади прямоугольника в rectangle.py
- dd62a9a: Add unit tests for circle and square - добавлены unit-тесты