from translate import Translator
import requests
from collections import defaultdict
questions = {"what's your name" : "I am a super-cool bot and my mission is to help you!",
             "how old are you" : "That's too philosophical a question"}
class TextAnalysis():

    memory = defaultdict(list)

    def __init__(self, text, owner):


        TextAnalysis.memory[owner].append(self)
        self.text = text
        self.translation = self.__translate(self.text, "en", "ru")

        # Задание №6
        if self.text.lower() in questions.keys():
            self.response = questions[self.text.lower()]
        else:
            self.response = self.get_answer()

    def get_answer(self):
        res = self.__translate("I don't know how to help", "en", "ru")
        return res

    def __translate(self, text, from_lang, to_lang):
        try:
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            translation = translator.translate(text)
            return translation
            # Задание №4
        except:
            return "Перевод не удался"