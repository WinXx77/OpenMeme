from core.qt import *
from core.font_handler import populate_font_combo, apply_font_to_layer
from core.text.style import set_bold, set_italic, set_all_caps

class TextSettingsDialog(QDialog):

    def __init__(self, layer, image_viewer, parent=None):
        super().__init__(parent)
        self.layer = layer
        self.image_viewer = image_viewer
        self.setWindowTitle('Text Settings')
        self.setMinimumWidth(420)
        self.setMaximumWidth(520)
        self._build_ui()
        self._load_layer_state()
        self._connect_signals()

    def _build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(12)
        font_layout = QHBoxLayout()
        font_label = QLabel('Font')
        self.font_combo = QComboBox()
        self.font_combo.setEditable(False)
        self.font_combo.setMaxVisibleItems(15)
        populate_font_combo(self.font_combo)
        self.remove_btn = QPushButton('Remove')
        self.remove_btn.setFixedWidth(90)
        font_layout.addWidget(font_label)
        font_layout.addWidget(self.font_combo)
        font_layout.addStretch()
        font_layout.addWidget(self.remove_btn)
        main_layout.addLayout(font_layout)
        style_layout = QHBoxLayout()
        self.all_caps_cb = QCheckBox('ALL CAPS')
        self.bold_cb = QCheckBox('Bold')
        self.italic_cb = QCheckBox('Italic')
        style_layout.addWidget(self.all_caps_cb)
        style_layout.addWidget(self.bold_cb)
        style_layout.addWidget(self.italic_cb)
        style_layout.addStretch()
        main_layout.addLayout(style_layout)
        effect_layout = QHBoxLayout()
        self.shadow_rb = QRadioButton('Shadow')
        self.outline_rb = QRadioButton('Outline')
        self.none_rb = QRadioButton('None')
        self.effect_group = QButtonGroup(self)
        self.effect_group.addButton(self.shadow_rb)
        self.effect_group.addButton(self.outline_rb)
        self.effect_group.addButton(self.none_rb)
        self.none_rb.setChecked(True)
        effect_layout.addWidget(self.shadow_rb)
        effect_layout.addWidget(self.outline_rb)
        effect_layout.addWidget(self.none_rb)
        effect_layout.addStretch()
        main_layout.addLayout(effect_layout)
        outline_layout = QHBoxLayout()
        outline_label = QLabel('Outline Width')
        self.outline_spin = QSpinBox()
        self.outline_spin.setRange(0, 50)
        self.outline_spin.setValue(5)
        self.outline_spin.setFixedWidth(80)
        outline_layout.addWidget(outline_label)
        outline_layout.addStretch()
        outline_layout.addWidget(self.outline_spin)
        main_layout.addLayout(outline_layout)
        max_font_layout = QHBoxLayout()
        max_font_label = QLabel('Max Font Size (px)')
        self.max_font_spin = QSpinBox()
        self.max_font_spin.setRange(1, 500)
        self.max_font_spin.setValue(50)
        self.max_font_spin.setFixedWidth(80)
        max_font_layout.addWidget(max_font_label)
        max_font_layout.addStretch()
        max_font_layout.addWidget(self.max_font_spin)
        main_layout.addLayout(max_font_layout)
        align_layout = QHBoxLayout()
        align_label = QLabel('Text Align')
        self.align_combo = QComboBox()
        self.align_combo.addItems(['Left', 'Center', 'Right'])
        align_layout.addWidget(align_label)
        align_layout.addStretch()
        align_layout.addWidget(self.align_combo)
        main_layout.addLayout(align_layout)
        valign_layout = QHBoxLayout()
        valign_label = QLabel('Vertical Align')
        self.valign_combo = QComboBox()
        self.valign_combo.addItems(['Top', 'Center', 'Bottom'])
        valign_layout.addWidget(valign_label)
        valign_layout.addStretch()
        valign_layout.addWidget(self.valign_combo)
        main_layout.addLayout(valign_layout)
        opacity_layout = QHBoxLayout()
        opacity_label = QLabel('Opacity')
        self.opacity_slider = QSlider(Qt.Horizontal)
        self.opacity_slider.setRange(0, 100)
        self.opacity_slider.setValue(100)
        self.opacity_value = QSpinBox()
        self.opacity_value.setRange(0, 100)
        self.opacity_value.setValue(100)
        self.opacity_value.setFixedWidth(70)
        opacity_layout.addWidget(opacity_label)
        opacity_layout.addWidget(self.opacity_slider)
        opacity_layout.addWidget(self.opacity_value)
        main_layout.addLayout(opacity_layout)
        self.ok_btn = QPushButton('OK')
        self.ok_btn.clicked.connect(self.accept)
        main_layout.addWidget(self.ok_btn)
        self.bring_top_btn = QPushButton('Bring to top layer')
        main_layout.addWidget(self.bring_top_btn)
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(separator)
        self.apply_all_btn = QPushButton('Apply these settings to ALL text boxes')
        main_layout.addWidget(self.apply_all_btn)

    def _connect_signals(self):
        self.font_combo.currentTextChanged.connect(self._on_font_changed)
        self.remove_btn.clicked.connect(self._on_remove_clicked)
        self.all_caps_cb.stateChanged.connect(self._on_all_caps_changed)
        self.bold_cb.stateChanged.connect(self._on_bold_changed)
        self.italic_cb.stateChanged.connect(self._on_italic_changed)
        self.shadow_rb.toggled.connect(self._on_effect_changed)
        self.outline_rb.toggled.connect(self._on_effect_changed)
        self.none_rb.toggled.connect(self._on_effect_changed)
        self.outline_spin.valueChanged.connect(self._on_outline_width_changed)
        self.max_font_spin.valueChanged.connect(self._on_max_font_changed)
        self.align_combo.currentIndexChanged.connect(self._on_align_changed)
        self.valign_combo.currentIndexChanged.connect(self._on_valign_changed)
        self.opacity_slider.valueChanged.connect(self._on_opacity_slider_changed)
        self.opacity_value.valueChanged.connect(self._on_opacity_spin_changed)
        self.bring_top_btn.clicked.connect(self._on_bring_to_top)
        self.apply_all_btn.clicked.connect(self._on_apply_all)

    def _on_font_changed(self):
        selected_font = self.font_combo.currentText()
        is_bold = self.bold_cb.isChecked()
        is_italic = self.italic_cb.isChecked()
        print('FONT CHANGED SIGNAL TRIGGERED')
        apply_font_to_layer(self.layer, selected_font)
        set_bold(self.layer, is_bold)
        set_italic(self.layer, is_italic)
        self.image_viewer.update()

    def _on_remove_clicked(self):
        pass

    def _on_all_caps_changed(self, state):
        enabled = state == Qt.Checked
        set_all_caps(self.layer, enabled)
        self.image_viewer.update()

    def _on_bold_changed(self, state):
        enabled = state == Qt.Checked
        set_bold(self.layer, enabled)
        print('Bold:', self.layer.font.bold())
        print('Dialog Layer ID:', id(self.layer))
        self.image_viewer.update()

    def _on_italic_changed(self, state):
        enabled = state == Qt.Checked
        set_italic(self.layer, enabled)
        self.image_viewer.update()

    def _on_effect_changed(self):
        pass

    def _on_outline_width_changed(self):
        pass

    def _on_max_font_changed(self):
        pass

    def _on_align_changed(self):
        pass

    def _on_valign_changed(self):
        pass

    def _on_opacity_slider_changed(self):
        pass

    def _on_opacity_spin_changed(self):
        pass

    def _on_bring_to_top(self):
        pass

    def _on_apply_all(self):
        pass

    def _load_layer_state(self):
        font = self.layer.font
        self.font_combo.blockSignals(True)
        self.bold_cb.blockSignals(True)
        self.italic_cb.blockSignals(True)
        self.all_caps_cb.blockSignals(True)
        index = self.font_combo.findText(font.family())
        if index >= 0:
            self.font_combo.setCurrentIndex(index)
        self.bold_cb.setChecked(font.bold())
        self.italic_cb.setChecked(font.italic())
        self.all_caps_cb.setChecked(getattr(self.layer, 'all_caps', False))
        self.font_combo.blockSignals(False)
        self.bold_cb.blockSignals(False)
        self.italic_cb.blockSignals(False)
        self.all_caps_cb.blockSignals(False)

    def _apply_all_current_states(self):
        selected_font = self.font_combo.currentText()
        apply_font_to_layer(self.layer, selected_font)
        set_bold(self.layer, self.bold_cb.isChecked())
        set_italic(self.layer, self.italic_cb.isChecked())
        set_all_caps(self.layer, self.all_caps_cb.isChecked())
        self.image_viewer.update()

    def accept(self):
        self._apply_all_current_states()
        super().accept()

    def reject(self):
        self._apply_all_current_states()
        super().reject()

    def closeEvent(self, event):
        self._apply_all_current_states()
        super().closeEvent(event)