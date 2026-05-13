import json
import os


def print_with_indent(value, indent=0):
    tab = indent * "\t"
    print(tab + value)


class Entry:
    def __init__(self, title, entries=None, parent=None):
        if entries is None:
            entries = []
        self.title = title
        self.entries = entries
        self.parent = parent

    def __str__(self):
        return self.title

    def __repr__(self):
        return self.title

    def add_entry(self, entry):
        self.entries.append(entry)
        entry.parent = self

    def print_entries(self, indent=0):
        print_with_indent(str(self), indent)
        for entry in self.entries:
            entry.print_entries(indent + 1)

    def json(self):
        res = {
            'title': self.title,
            'entries': [entry.json() for entry in self.entries]
        }
        return res

    @classmethod
    def from_json(cls, filename):
        new_entry = cls(filename['title'])
        for sub_entry in filename.get('entries', []):
            new_entry.add_entry(cls.from_json(sub_entry))
        return new_entry

    def save(self, path):
        with open(os.path.join(path, f'{self.title}.json'), 'w', encoding='utf-8') as f:
            json.dump(self.json(), f)

    @classmethod
    def load(cls, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = json.load(f)
            new_entry = cls.from_json(content)
            return new_entry




class EntryManager:
    def __init__(self, data_path):
        self.data_path = data_path
        self.entries = []

    def save(self):
        for entry in self.entries:
            with open(os.path.join(self.data_path, f'{entry.title}.json'), 'w', encoding='utf-8') as f:
                json.dump(entry.json(), f)

    def load(self):
        for filename in os.listdir(os.path.join('E', 'Work', 'FW', 'Python', 'TODO', self.data_path)):
            if filename.endswith('.json'):
                new_entry = Entry.load(os.path.join(self.data_path, filename))
                self.entries.append(new_entry)

    def add_entry(self, title: str):
        new_entry = Entry(title)
        self.entries.append(new_entry)
