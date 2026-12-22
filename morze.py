from datetime import datetime


class Morzecode:
    def __init__(self):
        self.morze = {
            'A': '.-', 'B': '-...', 'C': '-.-.',
            'D': '-..', 'E': '.', 'F': '..-.',
            'G': '--.', 'H': '....', 'I': '..',
            'J': '.---', 'K': '-.-', 'L': '.-..',
            'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.',
            'S': '...', 'T': '-', 'U': '..-',
            'V': '...-', 'W': '.--', 'X': '-..-',
            'Y': '-.--', 'Z': '--..',
            '0': '-----', '1': '.----', '2': '..---',
            '3': '...--', '4': '....-', '5': '.....',
            '6': '-....', '7': '--...', '8': '---..',
            '9': '----.'
        }

    def encode_word(self, word):
        res = []
        for i in word.upper():
            if i in self.morze:
                res.append(self.morze[i])
        return ' '.join(res)

    def encode_text(self, text):
        for i in text:
            if i.isalpha() and not i.isascii():
                raise ValueError('Invalid language')

        res = []
        for word in text.split():
            res.append(self.encode_word(word))
        return res

    def save(self, text, res):
        date = datetime.now().strftime('%d-%m-%Y_%H-%M-%S_%f')
        name = f'{date}.txt'

        with open(name, 'x', encoding='utf-8') as f:
            f.write(text + '\n\n')
            for i in res:
                f.write(i + '\n')

        return name


if __name__ == '__main__':
    text = input()
    morze = Morzecode()

    try:
        result = morze.encode_text(text)

        for i in result:
            print(i)

        morze.save(text, result)

    except ValueError as e:
        print(e)

    except OSError:
        print('Ошибка записи файла')
