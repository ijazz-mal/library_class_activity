import datetime
import json
import os


class BaseModel:
    def __init__(self, ID, **kwargs):
        self.ID = ID
        self.created = datetime.datetime.now()
        self.updated = datetime.datetime.now()
        self.extra = kwargs

    def to_dict(self):
        data = {
            "created": str(self.created),
            "updated": str(self.updated)
        }
        data.update(self.extra)
        return data

    def save(self):
        if os.path.exists("database.json"):
            with open("database.json", "r") as f:
                all_data = json.load(f)
        else:
            all_data = {}

        all_data[str(self.ID)] = self.to_dict()

        with open("database.json", "w") as f:
            json.dump(all_data, f, indent=4)


class Book(BaseModel):
    def __init__(self, title, author, year, genre):
        super().__init__(ID=title, author=author, year=year,
                         genre=genre, isborrowed=False, borrowed_by=None)
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isborrowed = False
        self.borrowed_by = None


class User(BaseModel):
    def __init__(self, name, ID):
        super().__init__(ID, name=name)
        self.name = name

    @staticmethod
    def load(ID):
        with open("database.json", "r") as f:
            all_data = json.load(f)
        data = all_data[str(ID)]
        return User(data["name"], ID)

    def borrow_book(self, book):
        if book.isborrowed:
            print(f"{book.title} is already borrowed by {book.borrowed_by}.")
        else:
            book.isborrowed = True
            book.borrowed_by = self.name
            book.extra["isborrowed"] = book.isborrowed
            book.extra["borrowed_by"] = book.borrowed_by
            book.save()
            self.save()
            print(f"{self.name} has borrowed {book.title}.")


book1 = Book("The Monkey King", "Gevz", 2050, "Sci-fi")
book1.save()

jayz = User("Jayz", 1)
jayz.save()

loaded_user = User.load(1)
loaded_user.borrow_book(book1)