# Лабораторная работа №9

## Лисёнков Алексей Сергеевич

## БИВТ-26-6-1

### group.py
#### Описание файла:
Модуль с функциями для работы с CSV-хранилищем студентов. Реализует служебные функции (`ensure_storage`, `load_students`, `save_students`) и CRUD-операции (`add_student`, `list_students`, `find_students`, `remove_student`, `update_student`). Каждая функция принимает путь к файлу первым аргументом и работает по схеме «загрузить → изменить → сохранить», а данные проверяются при чтении и записи.



### cli_students.py
#### Описание файла:
Консольная утилита на argparse с подкомандами `add`, `list`, `find`, `remove`, `update` и общим параметром --db. Она вызывает функции из `group.py` и выводит записи через `format_student`. Ошибки валидации печатаются в stderr с кодом возврата 1.


### Проверка работы

Команды запускались из корня репозитория. Хранилище:
`data/lab09/students.csv`

#### Добавление студента
```powershell
 python -m src.lab09.cli_students add --fio "Лисёнков Алексей Сергеевич" --birthdate 2008-09-16 --group "БИВТ-24-1" --gpa 5.0
```
![](../../images/lab09/add.png)

#### Файл после добавления
![](../../images/lab09/csv.png)

#### Поиск студента
```powershell
python -m src.lab09.cli_students find --q Лисёнков
```
![](../../images/lab09/search.png)

#### Поиск несуществующего студента
```powershell
 python -m src.lab09.cli_students find --q Неттакого
```
![](../../images/lab09/failSearch.png)

#### Добавление студента с невозмжным GPA
```powershell
python -m src.lab09.cli_students add --fio "Иванов Иван Петрович" --birthdate 2010-06-06 --group "ПМ-02-4" --gpa 228
```
![](../../images/lab09/invalidGPA.png)

#### Сортировка по GPA
```powershell
python -m src.lab09.cli_students list --sort gpa
```
![](../../images/lab09/sortGPA.png)

#### Вывод без сортировки
```powershell
python -m src.lab09.cli_students list
```
![](../../images/lab09/NOsort.png)

#### Обновление данных студента
```powershell
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.4  
```
![](../../images/lab09/update.png)