from django import forms

class QuizForm(forms.Form):
    name = forms.CharField(label="Твоё имя", max_length=50)

    def question(label, choices):
        return forms.ChoiceField(
            label=label,
            choices=choices,
            widget=forms.RadioSelect
        )

    q1 = question("1. Что выведет print(3 * 2 ** 2)?", [("12","12"),("24","24"),("18","18")])
    q2 = question("2. Какой тип у {'a':1}?", [("list","list"),("dict","dict"),("set","set")])
    q3 = question("3. Как объявить класс?", [("class My:","class My:"),("def My:","def My:"),("create My:","create My:")])
    q4 = question("4. Что делает range(5)?", [("0-4","0-4"),("1-5","1-5"),("0-5","0-5")])
    q5 = question("5. Какой оператор сравнения?", [("=","="),("==","=="),("===","===")])
    q6 = question("6. len('Python')?", [("5","5"),("6","6"),("7","7")])
    q7 = question("7. Что делает append()?", [("Добавляет","Добавляет"),("Удаляет","Удаляет"),("Сортирует","Сортирует")])
    q8 = question("8. Как создать кортеж?", [("[]","[]"),("{}","{}"),("()","()")])
    q9 = question("9. Что делает break?", [("Прерывает цикл","Прерывает цикл"),("Продолжает","Продолжает"),("Повторяет","Повторяет")])
    q10 = question("10. Что такое lambda?", [("Анонимная функция","Анонимная функция"),("Цикл","Цикл"),("Класс","Класс")])
    q11 = question("11. input() возвращает?", [("int","int"),("str","str"),("bool","bool")])
    q12 = question("12. Как импортировать модуль?", [("include","include"),("import","import"),("using","using")])
    q13 = question("13. list comprehension начинается с?", [("[]","[]"),("{}","{}"),("()","()")])
    q14 = question("14. Что делает pass?", [("Ничего","Ничего"),("Ошибка","Ошибка"),("Удаляет","Удаляет")])
    q15 = question("15. Как получить длину списка a?", [("len(a)","len(a)"),("a.len()","a.len()"),("size(a)","size(a)")])