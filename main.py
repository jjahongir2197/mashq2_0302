class Member:
    def __init__(self, name):
        self.name = name
        self.days_left = 0

    def add_days(self, days):
        self.days_left += days

    def visit(self):
        if self.days_left > 0:
            self.days_left -= 1
            print(self.name, "mashg‘ulot qildi")
        else:
            print("Abonement tugagan")

    def info(self):
        return f"{self.name} | Qolgan kun: {self.days_left}"


class Gym:
    def __init__(self):
        self.members = []

    def add_member(self, m):
        self.members.append(m)

    def show(self):
        for i, m in enumerate(self.members):
            print(i, m.info())


gym = Gym()

while True:
    print("\n1.A’zo 2.Kun qo‘shish 3.Kirish 4.Ro‘yxat 0.Exit")
    c = input(">>> ")

    if c == "1":
        gym.add_member(Member(input("Ism: ")))
    elif c == "2":
        gym.members[int(input("Index: "))].add_days(int(input("Kun: ")))
    elif c == "3":
        gym.members[int(input("Index: "))].visit()
    elif c == "4":
        gym.show()
    elif c == "0":
        break
