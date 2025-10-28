from collections import UserDict


class Field:
    '''
    Базовий клас для полів запису.
    '''
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    '''
    Клас для імені контакту.
    '''
    def __init__(self, value):
        '''
        Ініціалізація імені з валідацією.
        Args:
            value (str): ім'я контакту
        '''
        if not value or not value.strip():  # перевірка на пусте ім'я
            raise ValueError("Name cannot be empty")
        super().__init__(value.strip().title())


class Phone(Field):
    '''
    Клас для телефонного номера.
    '''
    def __init__(self, value):
        if not isinstance(value, str):
            raise TypeError("Phone number must be a string")
        value_str = value.strip()
        # перевірка на 10-значний числовий номер
        if not (value_str.isdigit() and len(value_str) == 10):
            raise ValueError("Phone number must be exactly 10 digits")
        super().__init__(value)

    def __eq__(self, other):
        '''
        Перевірка на рівність телефонних номерів.
        '''
        # Порівняння з іншим об'єктом Phone або рядком
        if isinstance(other, Phone):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other
        return False


class Record:
    '''
    Клас для запису контакту.
    '''
    def __init__(self, name):
        # Нормалізація і валідація імені
        if isinstance(name, str):
            name = Name(name)
        elif not isinstance(name, Name):
            raise TypeError("Name must be a string or an instance of Name")
        self.name = name
        self.phones = []

    def __norm_phone(self, phone):
        # нормалізація телефону
        if isinstance(phone, Phone):
            return phone
        elif isinstance(phone, str):
            return Phone(phone)
        else:
            raise TypeError("Phone must be a string or an instance of Phone")

    def add_phone(self, phone):
        phone_ = self.__norm_phone(phone)
        if phone_ in self.phones:
            raise ValueError("This phone number already exists.")
        self.phones.append(phone_)

    def remove_phone(self, phone):
        phone_ = self.__norm_phone(phone)
        if phone_ in self.phones:
            self.phones.remove(phone_)
        else:
            raise ValueError("This phone number does not exist.")

    def edit_phone(self, old_phone, new_phone):
        old_phone_ = self.__norm_phone(old_phone)
        new_phone_ = self.__norm_phone(new_phone)

        # Перевірка наявності старого номера телефону
        if old_phone_ not in self.phones:
            raise ValueError("Phone number for editing does not exist.")
        # якщо новий номер такий же, як старий, нічого не робимо
        if old_phone_ == new_phone_:
            return
        # Знаходимо індекс старого номера телефону
        idx_phone = self.phones.index(old_phone_)
        # Якщо новий номер вже існує, видаляємо старий номер
        # (не додаємо дублікат)
        if new_phone_ in self.phones:
            self.phones.pop(idx_phone)
            return
        # Інакше замінюємо старий номер на новий
        self.phones[idx_phone] = new_phone_

    def find_phone(self, phone):
        phone_ = self.__norm_phone(phone)
        for p in self.phones:
            if p == phone_:
                return p
        return None

    def __str__(self):
        if self.phones:
            phones = ", ".join(p.value for p in self.phones)
        else:
            phones = "No phones"
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record):
        if not isinstance(record, Record):
            raise TypeError("Only instances of Record can be added")
        self.data[record.name.value] = record

    def __norm_name(self, name):
        if isinstance(name, Name):
            return name.value
        if isinstance(name, str):
            return Name(name).value  # нормалізація + валідація
        raise TypeError("Name must be a string or an instance of Name")

    def find(self, name):
        key = self.__norm_name(name)
        return self.data.get(key)

    def delete(self, name):
        key = self.__norm_name(name)
        if key in self.data:
            del self.data[key]
        else:
            raise KeyError("This contact does not exist")

    def __str__(self):
        if self.data:
            return "\n".join(str(r) for r in self.data.values())
        return "Address book is empty"
