from qtpy import QtWidgets
from flowlayout import FlowLayout
from PyQt6.QtWidgets import QLabel, QLineEdit, QWidget, QHBoxLayout, QPushButton
import random
from ollama_jonny import *
from ui.window_folder_query_cloze_text import Ui_WindowFolderQueryClozeText
from ui.window_fill_cloze_text import Ui_WindowFillClozeText
from mongodb import *
from methods_manager import *


mongodb_manager = MongoDBManager()
methods_manager = SortFolders()
training = Training()
log = logger()

class WindowFolderQueryClozeText(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__(parent=None)
        self.ui = Ui_WindowFolderQueryClozeText()
        self.ui.setupUi(self)

        self.controller = controller


        folders = mongodb_manager.get_folders()
        folders = methods_manager.sort_folders(folders)

        self.controller = controller
        self.ui.pb_back.clicked.connect(self.controller.back_folder_query_cloze_text)


        self.ui.listWidget.clear()
        self.ui.listWidget.addItems(folders)
        self.ui.listWidget.itemClicked.connect(self.folder_chosen)

    def folder_chosen(self, item: QtWidgets.QListWidgetItem) -> None:
        """Takes the clicked folder and opens the folder's vocabularies for writing in the cloze text."""
        self.folder = item.text().strip("•").strip()
        self.controller.open_fill_cloze_text(self.folder)


class WindowFillClozeText(QtWidgets.QMainWindow):
    def __init__(self, controller, folder):
        super().__init__(parent=None)
        self.ui = Ui_WindowFillClozeText()
        self.ui.setupUi(self)

        self.controller = controller
        self.folder = folder
        self.five_vocabularies = self.choose_random_vocabularies()
        self.number_button = 0
        self.ollama_cannot_generate = 0

        self.ui.pb_back.clicked.connect(self.controller.back_fill_cloze_text)
        self.ui.pb_check.clicked.connect(self.activate_check_button)

        self.check_text()


    def get_vocabularies(self) -> list[str]:
        """Gets the vocabularies from the chosen folder of MongoDB."""
        return list(mongodb_manager.find_vocabularies(self.folder))

    def choose_random_vocabularies(self) -> list | None:
        """Chooses five random vocabularies."""
        vocabularies = self.get_vocabularies()
        if len(vocabularies) > 4:
            five_vocabularies = random.sample(vocabularies, 5)
            return five_vocabularies
        else:
            return None


    def get_text(self) -> str | None:
        """Ollama model creates a text from the given Dictionaries."""
        if self.five_vocabularies != None:
            return JonnyOllama.create_text(self,
                                        self.five_vocabularies[0],
                                        self.five_vocabularies[1],
                                        self.five_vocabularies[2],
                                        self.five_vocabularies[3],
                                        self.five_vocabularies[4]
                                    )


    def check_text(self) -> None:
        """Checks if the words in the text."""
        text = self.get_text()
        if text == None:
            self.window_without_cloze_text(
                "Error",
                "Ollama existiert nicht. Installiere Ollama."
            )
        else:
            self.check_list_english_words =  []
            if self.five_vocabularies != None:

                for i in range(5):
                    if self.five_vocabularies[i]["Englisch"] in text:
                        self.check_list_english_words.append(self.five_vocabularies[i]["Englisch"])
                if len(self.check_list_english_words) == 5:
                    self.text_list = self.separate_text(text)
                    text_parts, punctation_marks, number_text_part = self.separate_punctuation_marks(self.text_list)
                    self.create_cloze_text(
                        text_parts[0],
                        text_parts[1],
                        text_parts[2],
                        text_parts[3],
                        text_parts[4],
                        text_parts[5],
                        punctation_marks,
                        number_text_part
                    )

                    self.give_vocabularies_into_the_box()
                else:
                    log.logger.warning("Ollama muss den Text neu generieren. Es waren nicht alle Vokabeln enthalten.")
                    self.ollama_cannot_generate += 1
                    if self.ollama_cannot_generate > 3:
                        log.logger.error("Ollama konnte mit diesen Vokabeln den Text nicht generieren.")
                        self.window_without_cloze_text(
                            "Error",
                            "Ollama konnte keinen Text gernerieren."
                        )
                    else:
                        self.check_text()
            else:
                self.window_without_cloze_text(
                    "Zu wenige Vokabeln",
                    "Sie müssen mindestens fünf Vokabeln in diesem Ordner haben."
                )


    def check_input(self, index_list: list[int | str], list_inputs: list):
        """Checks, if the written vocabularies are correct."""
        for i in range(5):
            if not isinstance(list_inputs[i], QLineEdit):
                line_edit = list_inputs[i].findChild(QLineEdit)
                input = line_edit.text()
            else:
                input = list_inputs[i].text()
                line_edit = list_inputs[i]
            if input == index_list[i][1]:
                line_edit.setStyleSheet("QLineEdit { background-color: green }");
            else:
                line_edit.clear()
                line_edit.setText(index_list[i][1])
                line_edit.setStyleSheet("QLineEdit { color: red }")

    def window_without_cloze_text(self, title: str, message: str) -> None:
        """Creates the window without the cloze text."""
        self.ui.w_box.hide()
        self.ui.label_3.hide()
        self.ui.pb_check.hide()
        self.ui.label.setText(title)
        self.layout = FlowLayout()
        self.information = QLabel(message)
        self.layout.addWidget(self.information)
        self.ui.w_cloze_text.setLayout(self.layout)

    def activate_check_button(self) -> None:
        """Activates the button on the clicked vocabulary on the box."""
        self.check_input(self.index_list, self.list_inputs)


    def give_vocabularies_into_the_box(self) -> None:
        """Gives the five choosen vocabularies into the box."""
        self.five_vocabularies_pb = []
        for i in range(5):
            self.button_word = QPushButton(self.five_vocabularies[i]["Englisch"])
            self.five_vocabularies_pb.append(self.button_word)

        self.flow_layout = FlowLayout()

        for button in self.five_vocabularies_pb:
            self.flow_layout.addWidget(button)
            button.clicked.connect(lambda checked=False, btn=button: self.clicked_vocabulary(btn))
        self.ui.w_box.setLayout(self.flow_layout)


    def clicked_vocabulary (self, button: QPushButton) -> None:
        """Crosses out the clicked vocabulary and changes that on the second click."""
        font = button.font()
        if self.number_button % 2 == 0:
            self.number_button += 1
            font.setStrikeOut(True)
        else:
            self.number_button += 1
            font.setStrikeOut(False)
        button.setFont(font)


    def sort_words_indices(self, text: str) -> list:
        """Gets the indices of the words and sorts a list with word and it's index from low to large."""
        words_list = [self.check_list_english_words[i] for i in range(5)]
        index_list = [[text.index(word), word] for word in words_list]
        for j in range(4, 0, -1):
            for i in range(j):
                if index_list[i] > index_list[i + 1]:
                    a = index_list[i]
                    b = index_list[i + 1]
                    index_list[i] = b
                    index_list[i + 1] = a
        return index_list

    def separate_text(self, text) -> list:
        """Separates the text into piaces."""
        self.index_list = self.sort_words_indices(text)
        list_text = [text]
        for i in range(5):
            self.index_list[i][0] = list_text[i].index(self.index_list[i][1])
            index_ = self.index_list[i][0]
            word = self.index_list[i][1]
            length = len(word)
            list_text.append(list_text[i][index_ + length:])
            list_text[i] = list_text[i][:index_]
        return list_text

    def separate_punctuation_marks(self, list_text: list[str]) -> tuple[list[str], list[str], list[int]]:
        """Separates punctuation marks at a beginning of a string and saves it into a list."""
        list_punctuation_marks = []
        list_part = []
        for i in range(1, 6):
            if len(list_text[i]) != 1:
                if (list_text[i][0] == "." or
                    list_text[i][0] == "?" or
                    list_text[i][0] == "," or
                    list_text[i][0] == "!" or
                    list_text[i][0] == '"' or
                    list_text[i][0] == ";" or
                    list_text[i][0] == ":"):
                        list_punctuation_marks.append(list_text[i][0])
                        list_part.append(i)
                        list_text[i]= list_text[i][1:]
        return list_text, list_punctuation_marks, list_part

    def create_input_fields(self) -> list[QLineEdit]:
        """Creates the input fields in a fixed size."""
        list_inputs = []
        for i in range(5):
            input_field = QLineEdit()
            input_field.setFixedWidth(200)
            list_inputs.append(input_field)
        return list_inputs

    def connect_input_punctation_mark(
            self,
            list_inputs: list[QLineEdit],
            punctation_marks: list[str],
            number_text_part: list[int]
    ) -> list[QLineEdit]:
        """Takes the input with the punctation mark into one QWidget."""
        list_horizontal_layouts = []
        list_container = []
        list_labels_input = []
        for i in range(5):
            container = QWidget()
            horizontal_layout = QHBoxLayout()
            label_input = QLabel(container)
            list_horizontal_layouts.append(horizontal_layout)
            list_container.append(container)
            list_labels_input.append(label_input)

        for k, i in zip(punctation_marks, number_text_part):
            list_labels_input[i - 1].setText(k)
            list_horizontal_layouts[i - 1].addWidget(list_inputs[i - 1])
            list_horizontal_layouts[i - 1].addWidget(list_labels_input[i - 1])
            list_inputs[i - 1] = list_container[i - 1]

        for container, layout in zip(list_container, list_horizontal_layouts):
            container.setLayout(layout)
        return list_inputs

    def wrap_text(
            self,
            text_1: str,
            text_2: str,
            text_3: str,
            text_4: str,
            text_5: str,
            text_6:str,
            list_inputs: list[QLineEdit]
    ) -> list[QLabel | QWidget]:
        """Splits the words into QLabels that you can better wrap the text with the FlowLayout."""
        list_words_texts = [text.split(" ") for text in [text_1, text_2, text_3, text_4, text_5, text_6]]
        widgets = []
        objects = []

        for i, k in zip(list_words_texts, list_inputs):
            objects.append(i)
            objects.append(k)
        objects.append(list_words_texts[5])

        for object in objects:
            if isinstance(object, list):
                for word in object:
                    word = word + " "
                    label = QLabel(word)
                    widgets.append(label)
            else:
                widgets.append(object)
        return widgets

    def create_cloze_text(
            self,
            text_1: str,
            text_2: str,
            text_3: str,
            text_4: str,
            text_5: str,
            text_6: str,
            punctation_marks: list[str],
            number_text_part: list[int]
    ) -> None:
        """Creates with the FlowLayout a cloze text."""
        self.list_inputs = self.create_input_fields()
        list_inputs_punctation_marks = self.connect_input_punctation_mark(self.list_inputs, punctation_marks, number_text_part)
        widgets = self.wrap_text(text_1, text_2, text_3, text_4, text_5, text_6, list_inputs_punctation_marks)

        self.flow_layout = FlowLayout()

        for widget in widgets:
            self.flow_layout.addWidget(widget)

        self.ui.w_cloze_text.setLayout(self.flow_layout)





















