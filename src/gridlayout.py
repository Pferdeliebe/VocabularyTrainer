self.label = QLabel(text_1)
self.label_2 = QLabel(text_2)
self.label_3 = QLabel(text_3)
self.label_4 = QLabel(text_4)
self.label_5 = QLabel(text_5)
self.label_6 = QLabel(text_6)

self.input = QLineEdit()
self.input.setFixedWidth(200)
self.input_2 = QLineEdit()
self.input_2.setFixedWidth(200)
self.input_3 = QLineEdit()
self.input_3.setFixedWidth(200)
self.input_4 = QLineEdit()
self.input_4.setFixedWidth(200)
self.input_5 = QLineEdit()
self.input_5.setFixedWidth(200)
self.layout = QGridLayout()
font_metrics = self.label.fontMetrics()

widgets_list = [
    self.label,
    self.input,
    self.label_2,
    self.input_2,
    self.label_3,
    self.input_3,
    self.label_4,
    self.input_4,
    self.label_5,
    self.input_5,
    self.label_6
]

index_widgets = 0
        number_row = -1
        while index_widgets < 8:
            number_row += 1
            if widgets_list[index_widgets].sizeHint().width() > 600:
                self.layout.addWidget(widgets_list[index_widgets], number_row, 0, 1, 4)
                index_widgets += 1



            elif (widgets_list[index_widgets].sizeHint().width() <= 400
                  and widgets_list[index_widgets].sizeHint().width() > 200):
                self.layout.addWidget(widgets_list[index_widgets], number_row, 0, 1, 2)
                index_widgets += 1

                if (widgets_list[index_widgets].sizeHint().width() <= 341
                        and widgets_list[index_widgets].sizeHint().width() > 200):
                    self.layout.addWidget(widgets_list[index_widgets], number_row, 3, 1, 4)
                    index_widgets += 1

                elif (widgets_list[index_widgets + 1].sizeHint().width() <= 200
                      and widgets_list[index_widgets + 2].sizeHint().width() <= 141):
                    self.layout.addWidget(widgets_list[index_widgets + 2], number_row, 4)
                    index_widgets += 1


            elif widgets_list[index_widgets].sizeHint().width() <= 200:
                self.layout.addWidget(widgets_list[index_widgets], number_row, 1)
                index_widgets += 1

                if (widgets_list[index_widgets].sizeHint().width() <= 541
                        and widgets_list[index_widgets].sizeHint().width() > 400):
                    self.layout.addWidget(widgets_list[index_widgets], number_row, 2, 1, 4)
                    index_widgets += 1

                elif (widgets_list[index_widgets + 1].sizeHint().width() <= 200
                      and widgets_list[index_widgets + 2].sizeHint().width() > 200
                      and widgets_list[index_widgets + 2].sizeHint().width() <= 341):
                    self.layout.addWidget(widgets_list[index_widgets + 1], number_row, 2)
                    self.layout.addWidget(widgets_list[index_widgets + 2], number_row, 3, 1, 4)
                    index_widgets += 2

                elif (widgets_list[index_widgets + 1].sizeHint().width() > 200
                      and widgets_list[index_widgets + 1].sizeHint().width() <= 400):
                    self.layout.addWidget(widgets_list[index_widgets + 1], number_row, 2, 1, 3)
                    index_widgets += 1

                    if widgets_list[index_widgets + 1].sizeHint().width() <= 141:
                        self.layout.addWidget(widgets_list[index_widgets + 1], number_row, 4)
                        index_widgets += 1


            elif (widgets_list[index_widgets].sizeHint().width() > 400
                  and widgets_list[index_widgets].sizeHint().width() <= 600):
                self.layout.addWidget(widgets_list[index_widgets], number_row, 0, 1, 3)
                index_widgets += 1

                if (widgets_list[index_widgets].sizeHint().width() <= 141):
                    self.layout.addWidget(widgets_list[index_widgets], number_row, 4)
                    index_widgets += 1




            self.ui.w_cloze_text.setLayout(self.layout)