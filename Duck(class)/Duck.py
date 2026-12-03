# Ключевое слово - далее имя класса
class Duck:

    """
    У каждого класса есть обязательный метод - конструктор. 
    Если этот метод не определён явно - используется конструктор
    по умолчанию. 
    """

    """ Эти переменные (атрибуты) объявляются через self. Даже если объявить их здесь, обращение к ним осуществляется через self.
    name = "None"
    age = 0 
    """
    i = 0
    # Явная реализация конструктора
    # У этой функции специальное имя. 
    # В качестве параметра всегда указывается self.
    def __init__(self, i_name: str, i_age: int):
        #self - обращение к атрибуту (переменной) объекта
        #Он существует только внутри класса
        self.spicies = "Waterswim Bird"
        self.name = i_name
        self.age = i_age
        # Обращение к Глобальной Переменной Объектов Класса
        Duck.i += 1

    # Метод - функция внутри класса
    def quack(self):
        print("Quack!")

# Конкретная "утка" - объект, к которому присвоена переменная 
# ScrougeMc = Duck("Scrouge", 12)

# В скобках можно указать имя другого класса - так мы унаследуем атрибуты и методы
class RubberDuck(Duck):
    
    def __init__(self, i_name):
        # Функция для обращения к методу родителя
        super().__init__(i_name, 0)
        self.spicies = "Toy Rubber Duck"
        self.air = 100

    # Переопределение метода!
    def quack(self):
        print("Sqeak-sqeak")

    # Должна принимать силу сжатия N как параметр
    def deflate(self, N):
        self.air = self.air - N
        if self.air < 0:
            self.air = 0
        print("Было воздуха: ", self.air)
    # Должна принимать надув G как параметр со значением по умолчанию 25
    def inflate(self, G = 25):
        self.air = self.air + G
        if self.air > 100:
            self.air = 100
        print("Воздуха стало: ", self.air)

skebobMc = RubberDuck("Skebob")
print(skebobMc.name)
skebobMc.quack()
skebobMc.deflate(60)
skebobMc.inflate()