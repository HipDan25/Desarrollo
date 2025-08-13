import sys
import numpy as np
from PyQt5 import QtWidgets, QtGui, QtCore
import pyqtgraph as pg

class ParamDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("🫁 Configuración del Ventilador")
        self.setStyleSheet("""
            QDialog {
                background-color: #2b2b2b;
                color: white;
                border: 2px solid #444;
                border-radius: 10px;
            }
            QGroupBox {
                border: 1px solid #555;
                border-radius: 5px;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 5px 10px;
                color: white;
                font-weight: bold;
            }
            QSpinBox, QDoubleSpinBox {
                background-color: #3b3b3b;
                color: white;
                border: 1px solid #555;
                padding: 8px;
                border-radius: 5px;
                font-size: 14px;
                min-width: 80px;
            }
            QLabel {
                color: white;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #006060, stop:1 #008080);
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #008080, stop:1 #00a0a0);
            }
            QPushButton:pressed {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #004040, stop:1 #006060);
            }
            QComboBox {
                background-color: #3b3b3b;
                color: white;
                border: 1px solid #555;
                padding: 8px;
                border-radius: 5px;
                font-size: 14px;
                min-width: 100px;
            }
        """)
        main_layout = QtWidgets.QVBoxLayout(self)

        # Tipo de paciente
        patient_group = QtWidgets.QGroupBox("Paciente")
        patient_layout = QtWidgets.QVBoxLayout(patient_group)
        self.patient_type_label = QtWidgets.QLabel("Tipo de Paciente:")
        self.patient_type_combo = QtWidgets.QComboBox()
        self.patient_type_combo.addItems(["Adulto", "Niño", "Neonato"])
        self.patient_type_combo.currentIndexChanged.connect(self.update_patient_params) # Conectamos la señal
        patient_layout.addWidget(self.patient_type_label)
        patient_layout.addWidget(self.patient_type_combo)
        main_layout.addWidget(patient_group)

        # Parámetros del ventilador
        ventilator_group = QtWidgets.QGroupBox("Parámetros del Ventilador")
        ventilator_layout = QtWidgets.QFormLayout(ventilator_group)

        self.resp_rate = QtWidgets.QSpinBox()
        self.resp_rate.setRange(5, 40)
        self.resp_rate.setValue(15)
        ventilator_layout.addRow("Frecuencia Respiratoria (rpm):", self.resp_rate)

        self.tidal_volume = QtWidgets.QSpinBox()
        self.tidal_volume.setRange(200, 1000)
        self.tidal_volume.setValue(500)
        ventilator_layout.addRow("Volumen Tidal (ml):", self.tidal_volume)

        self.peep = QtWidgets.QSpinBox()
        self.peep.setRange(0, 20)
        self.peep.setValue(5)
        ventilator_layout.addRow("PEEP (cmH₂O):", self.peep)

        self.peak_pressure = QtWidgets.QSpinBox()
        self.peak_pressure.setRange(10, 40)
        self.peak_pressure.setValue(20)
        ventilator_layout.addRow("Presión Pico (cmH₂O):", self.peak_pressure)

        self.ie_ratio = QtWidgets.QDoubleSpinBox()
        self.ie_ratio.setRange(0.5, 3.0)
        self.ie_ratio.setSingleStep(0.1)
        self.ie_ratio.setValue(1.2)
        ventilator_layout.addRow("Relación I:E:", self.ie_ratio)

        self.pressure_support = QtWidgets.QSpinBox()
        self.pressure_support.setRange(5, 40)
        self.pressure_support.setValue(15)
        ventilator_layout.addRow("Presión Soporte (cmH₂O):", self.pressure_support)

        self.plateau_time = QtWidgets.QDoubleSpinBox()
        self.plateau_time.setRange(0.1, 1.0)
        self.plateau_time.setSingleStep(0.1)
        self.plateau_time.setValue(0.3)
        ventilator_layout.addRow("Tiempo Meseta (s):", self.plateau_time)

        self.resistance = QtWidgets.QDoubleSpinBox()
        self.resistance.setRange(5, 50)
        self.resistance.setSingleStep(0.5)
        self.resistance.setValue(10.0)
        ventilator_layout.addRow("Resistencia (cmH₂O/L/s):", self.resistance)

        self.compliance = QtWidgets.QDoubleSpinBox()
        self.compliance.setRange(0.01, 0.1)
        self.compliance.setSingleStep(0.01)
        self.compliance.setValue(0.05)
        ventilator_layout.addRow("Complianza (L/cmH₂O):", self.compliance)

        main_layout.addWidget(ventilator_group)

        # Botones
        button_box = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.Ok | QtWidgets.QDialogButtonBox.Cancel)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        main_layout.addWidget(button_box)

        self.setLayout(main_layout)

    def get_params(self):
        return {
            "resp_rate": self.resp_rate.value(),
            "tidal_volume": self.tidal_volume.value(),
            "peep": self.peep.value(),
            "peak_pressure": self.peak_pressure.value(),
            "ie_ratio": self.ie_ratio.value(),
            "pressure_support": self.pressure_support.value(),
            "plateau_time": self.plateau_time.value(),
            "resistance": self.resistance.value(),
            "compliance": self.compliance.value()
        }

    def update_patient_params(self, index):
        """
        Actualiza los parámetros del ventilador según el tipo de paciente seleccionado.
        """
        patient_type = self.patient_type_combo.currentText()
        if patient_type == "Adulto":
            self.resp_rate.setValue(15)
            self.tidal_volume.setValue(500)
            # ... (otros parámetros para adulto)
        elif patient_type == "Niño":
            self.resp_rate.setValue(25)
            self.tidal_volume.setValue(250)
            # ... (otros parámetros para niño)
        elif patient_type == "Neonato":
            self.resp_rate.setValue(35)
            self.tidal_volume.setValue(100)
            # ... (otros parámetros para neonato)

class WaitDialog(QtWidgets.QDialog):
    simulation_resumed = QtCore.pyqtSignal()
    simulation_stopped = QtCore.pyqtSignal()  # Nueva señal

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Simulador en Espera")
        self.setModal(True)
        self.setStyleSheet("""
            QDialog {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #1e3c72, stop:1 #2a52be); /* Gradiente de fondo */
                color: white;
                border: 2px solid #333;
                border-radius: 15px;
            }
            QLabel {
                color: white;
                font-weight: bold;
                font-size: 18px;
            }
            QPushButton {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00bfff, stop:1 #007fff); /* Gradiente para botones */
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 16px;
                transition: background-color 0.3s ease; /* Transición suave */
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #007fff, stop:1 #0059b3); /* Efecto hover */
            }
            QPushButton:pressed {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0059b3, stop:1 #004080); /* Efecto pressed */
            }
        """)
        self.resize(400, 200)
        layout = QtWidgets.QVBoxLayout(self)
        layout.setAlignment(QtCore.Qt.AlignCenter)

        self.label = QtWidgets.QLabel("Simulación en Espera")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(self.label)

        self.time_label = QtWidgets.QLabel("Tiempo en espera: 00:00")
        self.time_label.setAlignment(QtCore.Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 24px; margin-top: 20px;")
        layout.addWidget(self.time_label)

        button_layout = QtWidgets.QHBoxLayout()  # Layout para los botones
        self.resume_button = QtWidgets.QPushButton("Reanudar")
        self.resume_button.clicked.connect(self.resume_simulation)
        button_layout.addWidget(self.resume_button)

        self.stop_button = QtWidgets.QPushButton("Detener")  # Nuevo botón
        self.stop_button.clicked.connect(self.detener_simulacion)
        button_layout.addWidget(self.stop_button)

        layout.addLayout(button_layout)  # Agregamos el layout de botones

        self.elapsed_seconds = 0
        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

    def update_time(self):
        self.elapsed_seconds += 1
        mins = self.elapsed_seconds // 60
        secs = self.elapsed_seconds % 60
        self.time_label.setText(f"Tiempo en espera: {mins:02d}:{secs:02d}")

    def resume_simulation(self):
        self.timer.stop()
        self.simulation_resumed.emit()
        self.accept()

    def detener_simulacion(self):
        self.timer.stop()
        self.simulation_stopped.emit()  # Emitimos la señal
        self.accept()

class AjusteDialog(QtWidgets.QDialog):
    def __init__(self, parent=None, current_waveform="línea"):
        super().__init__(parent)
        self.setWindowTitle("Ajustes de Onda")
        self.setModal(True)
        self.setStyleSheet("background-color: #222; color: white;")
        self.resize(350, 180)
        layout = QtWidgets.QVBoxLayout(self)

        label = QtWidgets.QLabel("Configuración de la forma de onda")
        label.setAlignment(QtCore.Qt.AlignCenter)
        label.setStyleSheet("font-size: 18px; font-weight: bold; color: #00b4d8;")
        layout.addWidget(label)

        # Selector de forma de onda
        style_layout = QtWidgets.QHBoxLayout()
        style_label = QtWidgets.QLabel("Forma de onda:")
        style_label.setStyleSheet("color: white; font-weight: bold;")
        self.waveform_combo = QtWidgets.QComboBox()
        self.waveform_combo.addItems(["línea", "sólida"])
        self.waveform_combo.setCurrentText(current_waveform)
        self.waveform_combo.setStyleSheet("""
            QComboBox {
                background-color: #222;
                color: white;
                font-size: 14px;
                padding: 2px 8px;
                border-radius: 6px;
            }
        """)
        style_layout.addWidget(style_label)
        style_layout.addWidget(self.waveform_combo)
        layout.addLayout(style_layout)

        # Botones de acción
        btn_layout = QtWidgets.QHBoxLayout()
        self.cancel_btn = QtWidgets.QPushButton("Anular")
        self.cancel_btn.setStyleSheet("background-color: #b00020; color: white; font-size: 14px; padding: 6px 18px; border-radius: 6px;")
        self.save_btn = QtWidgets.QPushButton("Guardar")
        self.save_btn.setStyleSheet("background-color: #009688; color: white; font-size: 14px; padding: 6px 18px; border-radius: 6px;")
        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addWidget(self.save_btn)
        layout.addLayout(btn_layout)

        self.cancel_btn.clicked.connect(self.reject)
        self.save_btn.clicked.connect(self.accept)

    def get_waveform_style(self):
        return self.waveform_combo.currentText()


class VentanaPrincipal(QtWidgets.QMainWindow):  # Tu ventana principal
    def __init__(self):
        super().__init__()
        # ... (código de inicialización de la ventana principal, incluyendo botones, etc.)

    def detener_simulacion(self):  # <--- AQUÍ VA LA FUNCIÓN
        print("Simulación detenida!")
        # 1. Detener la simulación (ejemplo: detener un timer o hilo)
        # ... (código para detener la simulación)

        # 2. Mostrar la ventana de configuración (ParamDialog)
        dialog = ParamDialog(self)  # 'self' es la ventana principal
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            # 3. Obtener los nuevos parámetros
            params = dialog.get_params()
            print("Nuevos parámetros seleccionados:", params)
            # 4. Reiniciar la simulación con los nuevos parámetros
            # ... (código para iniciar la simulación con los nuevos parámetros)

    def mostrar_wait_dialog(self):
        wait_dialog = WaitDialog(self)
        wait_dialog.simulation_resumed.connect(self.reanudar_simulacion) # Asumiendo que reanudar_simulacion está definida
        wait_dialog.simulation_stopped.connect(self.detener_simulacion) # Conectamos la señal
        wait_dialog.exec_()

    def reanudar_simulacion(self):
        print("Simulación reanudada!")
        # ... (código para reanudar la simulación)

class VentilatorSimulator(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simulador de Ventilador - Versión Mejorada")
        self.setGeometry(100, 100, 1400, 700)
        self.setStyleSheet("background-color: #1e1e1e;")

        # Parámetros ventilatorios iniciales
        self.resp_rate = 15        # respiraciones por minuto
        self.tidal_volume = 500    # mL
        self.peep = 5              # cmH2O
        self.peak_pressure = 20    # cmH2O
        self.ie_ratio = 1.2        # Relación I:E
        self.time_index = 0        # Contador de tiempo para animación
        self.base_speed = 30       # Velocidad base de actualización (ms)
        self.ventilation_mode = "VC-CMV"  # Modo inicial
        self.pressure_support = 15  # cmH2O (para PC-CMV)
        self.plateau_time = 0.3     # segundos (para PC-CMV)
        self.resistance = 10.0      # cmH2O/L/s
        self.compliance = 0.05      # L/cmH2O

        # Parámetros de visualización
        self.max_cycles = 3        # Número máximo de ciclos a mostrar
        self.points_per_cycle = 200 # Puntos por ciclo respiratorio
        self.current_point = 0      # Punto actual en el ciclo

        # Límites iniciales de Y para cada gráfica
        self.y_ranges = {
            "pressure": [0, 40],
            "flow": [-60, 60],
            "volume": [0, 1200]
        }

        # Buffers para el barrido de 10 segundos
        self.segment_duration = 10
        self.dt = 0.1
        self.n_points = int(self.segment_duration / self.dt) + 1
        self.segment_time_data = np.linspace(0, self.segment_duration, self.n_points)
        self.segment_pressure_data = np.full(self.n_points, np.nan)
        self.segment_flow_data = np.full(self.n_points, np.nan)
        self.segment_volume_data = np.full(self.n_points, np.nan)
        self.last_t_segment = 0

        self.waiting = False  # Estado de espera

        self.init_ui()
        self.start_simulation()

    def init_ui(self):
        main_widget = QtWidgets.QWidget()
        main_layout = QtWidgets.QHBoxLayout(main_widget)

        # Panel izquierdo (Monitor)
        left_panel = QtWidgets.QVBoxLayout()
        monitor_params = [
            ("Modo", self.ventilation_mode, "#004040", 18),
            ("PIP", f"{self.peak_pressure} cmH₂O", "#006060", 16),
            ("Pplat", "18 cmH₂O", "#006060", 16),
            ("PEEP", f"{self.peep} cmH₂O", "#006060", 16),
            ("Vt", f"{self.tidal_volume} mL", "#006060", 16),
            ("FR", f"{self.resp_rate} rpm", "#006060", 16),
            ("I:E", f"1:{self.ie_ratio}", "#006060", 16),
            ("SpO₂", "98%", "#008080", 16)
        ]
        self.labels = {}
        for text, value, color, size in monitor_params:
            label = QtWidgets.QLabel(f"{text}: {value}")
            label.setStyleSheet(f"""
                color: white;
                background-color: {color};
                padding: 6px;
                border-radius: 4px;
                font-weight: bold;
            """)
            label.setFont(QtGui.QFont("Arial", size))
            label.setAlignment(QtCore.Qt.AlignCenter)
            left_panel.addWidget(label)
            left_panel.addSpacing(8)
            self.labels[text] = label

        # Panel central (Gráficas)
        graph_panel = QtWidgets.QVBoxLayout()
        graph_style = {
            'background': "#000000FF",
            'axisColor': '#ffffff',
            'textColor': '#ffffff',
            'tickColor': '#ffffff'
        }
        self.pressure_graph = pg.PlotWidget()
        self.setup_graph(self.pressure_graph, "Presión (cmH₂O)", 'y', **graph_style)
        self.pressure_curve = self.pressure_graph.plot(pen=pg.mkPen(color=(255, 255, 0), width=2))
        self.pressure_graph.setYRange(*self.y_ranges["pressure"])

        self.flow_graph = pg.PlotWidget()
        self.setup_graph(self.flow_graph, "Flujo (L/min)", 'm', **graph_style)
        self.flow_curve = self.flow_graph.plot(pen=pg.mkPen(color=(255, 0, 255), width=2))
        self.flow_graph.setYRange(*self.y_ranges["flow"])

        self.volume_graph = pg.PlotWidget()
        self.setup_graph(self.volume_graph, "Volumen (mL)", 'g', **graph_style)
        self.volume_curve = self.volume_graph.plot(pen=pg.mkPen(color=(0, 255, 0), width=2))
        self.volume_graph.setYRange(*self.y_ranges["volume"])

        for graph in [self.pressure_graph, self.flow_graph, self.volume_graph]:
            graph_panel.addWidget(graph)
            graph.setMinimumHeight(180)
            graph.setMaximumHeight(200)

        # Panel derecho (Controles)
        right_panel = QtWidgets.QVBoxLayout()
        mode_group = QtWidgets.QGroupBox("Modo de Ventilación")
        mode_group.setStyleSheet("""
            QGroupBox {
                color: white; 
                border: 1px solid #444; 
                margin-top: 10px;
                padding: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        mode_layout = QtWidgets.QHBoxLayout()
        self.vc_button = QtWidgets.QPushButton("VC-CMV")
        self.pc_button = QtWidgets.QPushButton("PC-CMV")
        for button in [self.vc_button, self.pc_button]:
            button.setCheckable(True)
            button.setStyleSheet("""
                QPushButton {
                    background-color: #333;
                    color: white;
                    border: 1px solid #555;
                    padding: 8px;
                    min-width: 100px;
                }
                QPushButton:checked {
                    background-color: #006060;
                    font-weight: bold;
                }
            """)
            mode_layout.addWidget(button)
        self.vc_button.setChecked(True)
        self.vc_button.clicked.connect(lambda: self.set_ventilation_mode("VC-CMV"))
        self.pc_button.clicked.connect(lambda: self.set_ventilation_mode("PC-CMV"))
        mode_group.setLayout(mode_layout)
        right_panel.addWidget(mode_group)

        control_group = QtWidgets.QGroupBox("Ajustes Ventilatorios")
        control_group.setStyleSheet(mode_group.styleSheet())
        control_layout = QtWidgets.QVBoxLayout()
        common_controls = [
            ("FR", self.resp_rate, 5, 40, self.set_resp_rate),
            ("PEEP", self.peep, 0, 20, self.set_peep),
            ("I:E", self.ie_ratio, 0.5, 3, self.set_ie_ratio)
        ]
        for text, value, min_val, max_val, callback in common_controls:
            layout = QtWidgets.QHBoxLayout()
            label = QtWidgets.QLabel(f"{text}:")
            label.setStyleSheet("color: white;")
            label.setFont(QtGui.QFont("Arial", 10))
            if text == "I:E":
                spinbox = QtWidgets.QDoubleSpinBox()
                spinbox.setSingleStep(0.1)
            else:
                spinbox = QtWidgets.QSpinBox()
            spinbox.setRange(min_val, max_val)
            spinbox.setValue(value)
            spinbox.setStyleSheet("""
                QSpinBox, QDoubleSpinBox {
                    background-color: #333;
                    color: white;
                    border: 1px solid #555;
                    padding: 5px;
                    min-width: 80px;
                }
            """)
            spinbox.valueChanged.connect(callback)
            layout.addWidget(label)
            layout.addWidget(spinbox)
            control_layout.addLayout(layout)

        self.vc_controls = QtWidgets.QWidget()
        vc_layout = QtWidgets.QVBoxLayout()
        v_tidal_layout = QtWidgets.QHBoxLayout()
        v_tidal_label = QtWidgets.QLabel("Vt:")
        v_tidal_label.setStyleSheet("color: white;")
        v_tidal_label.setFont(QtGui.QFont("Arial", 10))
        self.v_tidal_spin = QtWidgets.QSpinBox()
        self.v_tidal_spin.setRange(200, 1000)
        self.v_tidal_spin.setValue(self.tidal_volume)
        self.v_tidal_spin.setStyleSheet(spinbox.styleSheet())
        self.v_tidal_spin.valueChanged.connect(self.set_tidal_volume)
        v_tidal_layout.addWidget(v_tidal_label)
        v_tidal_layout.addWidget(self.v_tidal_spin)
        vc_layout.addLayout(v_tidal_layout)
        pip_layout = QtWidgets.QHBoxLayout()
        pip_label = QtWidgets.QLabel("PIP:")
        pip_label.setStyleSheet("color: white;")
        pip_label.setFont(QtGui.QFont("Arial", 10))
        self.pip_spin = QtWidgets.QSpinBox()
        self.pip_spin.setRange(10, 40)
        self.pip_spin.setValue(self.peak_pressure)
        self.pip_spin.setStyleSheet(spinbox.styleSheet())
        self.pip_spin.valueChanged.connect(self.set_peak_pressure)
        pip_layout.addWidget(pip_label)
        pip_layout.addWidget(self.pip_spin)
        vc_layout.addLayout(pip_layout)
        self.vc_controls.setLayout(vc_layout)
        control_layout.addWidget(self.vc_controls)

        self.pc_controls = QtWidgets.QWidget()
        pc_layout = QtWidgets.QVBoxLayout()
        p_support_layout = QtWidgets.QHBoxLayout()
        p_support_label = QtWidgets.QLabel("Presión Soporte:")
        p_support_label.setStyleSheet("color: white;")
        p_support_label.setFont(QtGui.QFont("Arial", 10))
        self.p_support_spin = QtWidgets.QSpinBox()
        self.p_support_spin.setRange(5, 40)
        self.p_support_spin.setValue(self.pressure_support)
        self.p_support_spin.setStyleSheet(spinbox.styleSheet())
        self.p_support_spin.valueChanged.connect(self.set_pressure_support)
        p_support_layout.addWidget(p_support_label)
        p_support_layout.addWidget(self.p_support_spin)
        pc_layout.addLayout(p_support_layout)
        plat_time_layout = QtWidgets.QHBoxLayout()
        plat_time_label = QtWidgets.QLabel("Tiempo Meseta (s):")
        plat_time_label.setStyleSheet("color: white;")
        plat_time_label.setFont(QtGui.QFont("Arial", 10))
        self.plat_time_spin = QtWidgets.QDoubleSpinBox()
        self.plat_time_spin.setRange(0.1, 1.0)
        self.plat_time_spin.setSingleStep(0.1)
        self.plat_time_spin.setValue(self.plateau_time)
        self.plat_time_spin.setStyleSheet(spinbox.styleSheet())
        self.plat_time_spin.valueChanged.connect(self.set_plateau_time)
        plat_time_layout.addWidget(plat_time_label)
        plat_time_layout.addWidget(self.plat_time_spin)
        pc_layout.addLayout(plat_time_layout)
        mech_layout = QtWidgets.QVBoxLayout()
        resist_layout = QtWidgets.QHBoxLayout()
        resist_label = QtWidgets.QLabel("Resistencia (cmH₂O/L/s):")
        resist_label.setStyleSheet("color: white;")
        resist_label.setFont(QtGui.QFont("Arial", 10))
        self.resist_spin = QtWidgets.QDoubleSpinBox()
        self.resist_spin.setRange(5, 50)
        self.resist_spin.setSingleStep(0.5)
        self.resist_spin.setValue(self.resistance)
        self.resist_spin.setStyleSheet(spinbox.styleSheet())
        self.resist_spin.valueChanged.connect(self.set_resistance)
        resist_layout.addWidget(resist_label)
        resist_layout.addWidget(self.resist_spin)
        mech_layout.addLayout(resist_layout)
        compl_layout = QtWidgets.QHBoxLayout()
        compl_label = QtWidgets.QLabel("Complianza (L/cmH₂O):")
        compl_label.setStyleSheet("color: white;")
        compl_label.setFont(QtGui.QFont("Arial", 10))
        self.compl_spin = QtWidgets.QDoubleSpinBox()
        self.compl_spin.setRange(0.01, 0.1)
        self.compl_spin.setSingleStep(0.01)
        self.compl_spin.setValue(self.compliance)
        self.compl_spin.setStyleSheet(spinbox.styleSheet())
        self.compl_spin.valueChanged.connect(self.set_compliance)
        compl_layout.addWidget(compl_label)
        compl_layout.addWidget(self.compl_spin)
        mech_layout.addLayout(compl_layout)
        pc_layout.addLayout(mech_layout)
        self.pc_controls.setLayout(pc_layout)
        control_layout.addWidget(self.pc_controls)
        self.pc_controls.hide()
        control_group.setLayout(control_layout)
        right_panel.addWidget(control_group)

        # --- Apartado de botones de escalado para cada gráfica ---
        scale_section = QtWidgets.QGroupBox("Escalado de Gráficas")
        scale_section.setStyleSheet("""
            QGroupBox {
                color: white;
                border: 1px solid #444;
                margin-top: 10px;
                padding: 10px;
                font-weight: bold;
            }
        """)
        scale_layout = QtWidgets.QVBoxLayout(scale_section)
        # Presión
        pressure_layout = QtWidgets.QHBoxLayout()
        lbl_pressure = QtWidgets.QLabel("Presión:")
        lbl_pressure.setStyleSheet("color: yellow; font-weight: bold;")
        btn_pressure_plus = QtWidgets.QPushButton("+")
        btn_pressure_minus = QtWidgets.QPushButton("-")
        btn_pressure_plus.setFixedWidth(40)
        btn_pressure_minus.setFixedWidth(40)
        def zoom_pressure(factor):
            y_min, y_max = self.y_ranges["pressure"]
            y_center = (y_max + y_min) / 2
            y_half_range = (y_max - y_min) / 2 * factor
            y_half_range = max(y_half_range, 1)
            new_min = y_center - y_half_range
            new_max = y_center + y_half_range
            self.y_ranges["pressure"] = [new_min, new_max]
            self.pressure_graph.setYRange(new_min, new_max, padding=0)
        btn_pressure_plus.clicked.connect(lambda: zoom_pressure(0.8))
        btn_pressure_minus.clicked.connect(lambda: zoom_pressure(1.25))
        pressure_layout.addWidget(lbl_pressure)
        pressure_layout.addWidget(btn_pressure_plus)
        pressure_layout.addWidget(btn_pressure_minus)
        scale_layout.addLayout(pressure_layout)
        # Flujo
        flow_layout = QtWidgets.QHBoxLayout()
        lbl_flow = QtWidgets.QLabel("Flujo:")
        lbl_flow.setStyleSheet("color: magenta; font-weight: bold;")
        btn_flow_plus = QtWidgets.QPushButton("+")
        btn_flow_minus = QtWidgets.QPushButton("-")
        btn_flow_plus.setFixedWidth(40)
        btn_flow_minus.setFixedWidth(40)
        def zoom_flow(factor):
            y_min, y_max = self.y_ranges["flow"]
            y_center = (y_max + y_min) / 2
            y_half_range = (y_max - y_min) / 2 * factor
            y_half_range = max(y_half_range, 1)
            new_min = y_center - y_half_range
            new_max = y_center + y_half_range
            self.y_ranges["flow"] = [new_min, new_max]
            self.flow_graph.setYRange(new_min, new_max)
        btn_flow_plus.clicked.connect(lambda: zoom_flow(0.8))
        btn_flow_minus.clicked.connect(lambda: zoom_flow(1.25))
        flow_layout.addWidget(lbl_flow)
        flow_layout.addWidget(btn_flow_plus)
        flow_layout.addWidget(btn_flow_minus)
        scale_layout.addLayout(flow_layout)
        # Volumen
        volume_layout = QtWidgets.QHBoxLayout()
        lbl_volume = QtWidgets.QLabel("Volumen:")
        lbl_volume.setStyleSheet("color: lime; font-weight: bold;")
        btn_volume_plus = QtWidgets.QPushButton("+")
        btn_volume_minus = QtWidgets.QPushButton("-")
        btn_volume_plus.setFixedWidth(40)
        btn_volume_minus.setFixedWidth(40)
        def zoom_volume(factor):
            y_min, y_max = self.y_ranges["volume"]
            y_center = (y_max + y_min) / 2
            y_half_range = (y_max - y_min) / 2 * factor
            y_half_range = max(y_half_range, 1)
            new_min = y_center - y_half_range
            new_max = y_center + y_half_range
            self.y_ranges["volume"] = [new_min, new_max]
            self.volume_graph.setYRange(new_min, new_max)
        btn_volume_plus.clicked.connect(lambda: zoom_volume(0.8))
        btn_volume_minus.clicked.connect(lambda: zoom_volume(1.25))
        volume_layout.addWidget(lbl_volume)
        volume_layout.addWidget(btn_volume_plus)
        volume_layout.addWidget(btn_volume_minus)
        scale_layout.addLayout(volume_layout)
        right_panel.addWidget(scale_section)
        right_panel.addStretch()

        # --- BOTÓN "En Espera" en la parte inferior derecha ---
        self.wait_button = QtWidgets.QPushButton("En Espera")
        icon = QtGui.QIcon("Pause.png")  # Cambia la ruta si tu imagen tiene otro nombre o ubicación
        self.wait_button.setIcon(icon)
        self.wait_button.setIconSize(QtCore.QSize(60, 60))
        self.wait_button.setStyleSheet("""
            QPushButton {
                background-color: #c09000;
                color: white;
                font-weight: bold;
                font-size: 16px;
                padding: 1px;
                border-radius: 8px;
                margin-top: 20px;
            }
            QPushButton:hover {
                background-color: #e0b000;
            }
        """)
        self.wait_button.clicked.connect(self.enter_wait_mode)
        # --- BOTÓN "Congelar" junto al botón "En Espera" ---
        self.freeze_button = QtWidgets.QPushButton("Congelar")
        icon_freeze = QtGui.QIcon("Freeze.png")  # Cambia la ruta si tu imagen tiene otro nombre o ubicación
        self.freeze_button.setIcon(icon_freeze)
        self.freeze_button.setIconSize(QtCore.QSize(60, 60))
        self.freeze_button.setCheckable(True)
        self.freeze_button.setStyleSheet("""
            QPushButton {
                background-color: #0077b6;
                color: white;
                font-weight: bold;
                font-size: 16px;
                padding: 1 px;
                border-radius: 8px;
                margin-top: 20px;
            }
            QPushButton:checked {
                background-color: #023e8a;
            }
        """)
        self.freeze_button.clicked.connect(self.toggle_freeze)

        # Layout horizontal para los dos botones
        bottom_buttons_layout = QtWidgets.QHBoxLayout()
        bottom_buttons_layout.addWidget(self.wait_button)
        bottom_buttons_layout.addWidget(self.freeze_button)
        right_panel.addLayout(bottom_buttons_layout)

        # --- BOTÓN "Ajuste" ---
        self.ajuste_button = QtWidgets.QPushButton("Ajuste")
        icon_ajuste = QtGui.QIcon("settings.png")  # Cambia la ruta si tu imagen tiene otro nombre o ubicación
        self.ajuste_button.setIcon(icon_ajuste)
        self.ajuste_button.setIconSize(QtCore.QSize(32, 32))
        self.ajuste_button.setStyleSheet("""
            QPushButton {
                background-color: #495057;
                color: white;
                font-weight: bold;
                font-size: 14px;
                padding: 4px 10px;
                border-radius: 6px;
                margin-top: 8px;
                min-width: 110px;
            }
            QPushButton:hover {
                background-color: #6c757d;
            }
        """)
        self.ajuste_button.clicked.connect(self.open_ajuste_dialog)
        bottom_buttons_layout.addWidget(self.ajuste_button)

        main_layout.addLayout(left_panel, 1)
        main_layout.addLayout(graph_panel, 2)
        main_layout.addLayout(right_panel, 1)
        self.setCentralWidget(main_widget)

        self.waveform_style = "línea"
        self.set_waveform_style(self.waveform_style)

    def setup_graph(self, graph, title, color, **kwargs):
        graph.setBackground(kwargs['background'])
        graph.setTitle(title, color=kwargs['textColor'], size="10pt")
        graph.setLabel('left', text=title, color=kwargs['textColor'])
        graph.setLabel('bottom', text="Tiempo (s)", color=kwargs['textColor'])
        graph.showGrid(x=True, y=True, alpha=0.3)
        graph.setMouseEnabled(x=False, y=False)
        graph.getAxis('left').setPen(kwargs['axisColor'])
        graph.getAxis('bottom').setPen(kwargs['axisColor'])

    def reset_buffers(self):
        self.current_point = 0

    def generate_next_point(self):
        # total_time = 60 / max(1, self.resp_rate)
        # insp_time = total_time * (self.ie_ratio / (1 + self.ie_ratio))
        # exp_time = total_time - insp_time
        # cycle_progress = (self.time_index % total_time) / total_time
        # if self.ventilation_mode == "VC-CMV":
        #     if cycle_progress * total_time < insp_time:
        #         x = cycle_progress * total_time / insp_time
        #         flow = 60 * (self.tidal_volume/1000) / insp_time * (1 - x)**2
        #         pressure = self.peep + (self.peak_pressure - self.peep) * (1 - np.exp(-4*x))
        #         volume = self.tidal_volume * 0.5 * (1 - np.cos(np.pi * x))
        #     else:
        #         x = (cycle_progress * total_time - insp_time) / exp_time
        #         flow = -60 * (self.tidal_volume/1000) / exp_time * np.exp(-4*x)
        #         pressure = self.peep + (self.peak_pressure - self.peep) * np.exp(-4*x)
        #         volume = self.tidal_volume * np.exp(-4*x) 
        """Genera el siguiente punto de datos según el modo actual"""
        total_time = 60 / max(1, self.resp_rate)
        """**************"""
        insp_time = total_time * (1/ (1 + (1/self.ie_ratio)))
        exp_time = total_time *(1/(1 + self.ie_ratio))
        esp_time= total_time - insp_time
        cycle_progress = (self.time_index % total_time) / total_time
        current_time_in_cycle = (self.time_index % total_time)
        
        if self.ventilation_mode == "VC-CMV":
            # Modo Controlado por Volumen
            if cycle_progress * total_time < insp_time:
                # Fase inspiratoria
                x = cycle_progress * total_time / insp_time
                
                #hace que la señal salga cuadrada
                flow = (self.tidal_volume/1000) / insp_time *60
                #ti_trasncurrido = current_time_in_cycle
                #flow = self.calcular_flujo_insp(ti_trasncurrido, insp_time)
                
                # Volumen durante inspiración (forma sinusoidal)
                volume = self.tidal_volume * 0.5 * (1 - np.cos(np.pi * x))
                if current_time_in_cycle < insp_time:
                    x = current_time_in_cycle / insp_time
                    pressure = self.peep + (self.peak_pressure - self.peep) * (1 - np.exp(-2*x))
                else:
                    #caida del PEEP
                    pressure=self.peep
                    # if self.peep > 1:
                    #     pressure=self.peep
                    # else:
                    #     if self.peep <= 1:
                    #         pressure=self.peep + 0.4
                    
                #pressure = self.peep + (self.peak_pressure - self.peep) * (1 - np.exp(-4*x))
                
                
            else:
                # Fase espiratoria
                x = (cycle_progress * total_time - insp_time) / exp_time
                flow = -50 * np.exp(-7*x)
                #flow = -60 * (self.tidal_volume/1000) / exp_time * np.exp(-8*x)
                #flow=((-self.peak_pressure - self.peep) / self.resistance)np.exp((-1(x-insp_time))*(self.resistance*self.compliance))
                
                if self.peep > 1:
                        pressure=self.peep
                else:
                        if self.peep <= 1:
                            pressure=self.peep + 0.4
                #pressure = self.peep + (self.peak_pressure - self.peep) * np.exp(-4*x)
                
                # Volumen durante espiración (decaimiento exponencial)
                volume = self.tidal_volume * np.exp(-8*x)
        else:
            ramp_time = insp_time * 0.2
            plateau_time = min(self.plateau_time, insp_time * 0.5)
            release_time = insp_time * 0.1
            current_time_in_cycle = cycle_progress * total_time
            if current_time_in_cycle < ramp_time:
                x = current_time_in_cycle / ramp_time
                pressure = self.peep + self.pressure_support * (1 - np.exp(-5*x))
            elif current_time_in_cycle < ramp_time + plateau_time:
                pressure = self.peep + self.pressure_support
            elif current_time_in_cycle < insp_time:
                x = (current_time_in_cycle - ramp_time - plateau_time) / (insp_time - ramp_time - plateau_time)
                pressure = self.peep + self.pressure_support * np.exp(-8*x)
            else:
                x = (current_time_in_cycle - insp_time) / exp_time
                pressure = self.peep + (self.peak_pressure - self.peep) * np.exp(-5*x)
            peak_flow = (self.pressure_support / self.resistance) * 60
            if current_time_in_cycle < ramp_time:
                x = current_time_in_cycle / ramp_time
                flow = peak_flow * (1 - x**2)
            elif current_time_in_cycle < ramp_time + plateau_time:
                flow = peak_flow * 0.3
            elif current_time_in_cycle < insp_time:
                flow = peak_flow * 0.1
            else:
                x = (current_time_in_cycle - insp_time) / exp_time
                flow = -peak_flow * 0.7 * np.exp(-6*x)
            if current_time_in_cycle < insp_time:
                if current_time_in_cycle < ramp_time:
                    x = current_time_in_cycle / ramp_time
                    volume = self.tidal_volume * 0.5 * (1 - np.cos(np.pi * x/2))
                elif current_time_in_cycle < ramp_time + plateau_time:
                    x = (current_time_in_cycle - ramp_time) / plateau_time
                    volume = self.tidal_volume * (0.5 + 0.4 * x)
                else:
                    x = (current_time_in_cycle - ramp_time - plateau_time) / (insp_time - ramp_time - plateau_time)
                    volume = self.tidal_volume * (0.9 + 0.1 * (1 - x))
            else:
                x = (current_time_in_cycle - insp_time) / exp_time
                volume = self.tidal_volume * np.exp(-5*x)
        return self.time_index, pressure, flow, volume

    def update_graphs(self):
        t, pressure, flow, volume = self.generate_next_point()
        t_segment = t % self.segment_duration
        idx = int(round(t_segment / self.dt))

        # --- Gap móvil: solo limpia el área del barrido ---
        gap_width = 0.5
        gap_points = int(gap_width / self.dt)
        gap_start = idx
        gap_end = min(idx + gap_points, self.n_points)
        self.segment_pressure_data[gap_start:gap_end] = np.nan
        self.segment_flow_data[gap_start:gap_end] = np.nan
        self.segment_volume_data[gap_start:gap_end] = np.nan
        if gap_start > 0:
            self.segment_pressure_data[idx - 1] = pressure
            self.segment_flow_data[idx - 1] = flow
            self.segment_volume_data[idx - 1] = volume

        # Visualización
        if not getattr(self, 'frozen', False):
            if self.waveform_style == "sólida":
                # El área coloreada solo hasta el inicio del gap (no incluye el gap)
                gap_start = idx
                self.pressure_curve.setData(self.segment_time_data[:gap_start], self.segment_pressure_data[:gap_start])
                self.flow_curve.setData(self.segment_time_data[:gap_start], self.segment_flow_data[:gap_start])
                self.volume_curve.setData(self.segment_time_data[:gap_start], self.segment_volume_data[:gap_start])
            else:
                self.pressure_curve.setData(self.segment_time_data, self.segment_pressure_data)
                self.flow_curve.setData(self.segment_time_data, self.segment_flow_data)
                self.volume_curve.setData(self.segment_time_data, self.segment_volume_data)

        x_min = 0
        x_max = self.segment_duration
        for graph in [self.pressure_graph, self.flow_graph, self.volume_graph]:
            graph.setXRange(x_min, x_max, padding=0)
        self.last_t_segment = t_segment
        self.time_index += self.dt

    def set_ventilation_mode(self, mode):
        self.ventilation_mode = mode
        self.labels["Modo"].setText(f"Modo: {mode}")
        if mode == "VC-CMV":
            self.vc_button.setChecked(True)
            self.pc_button.setChecked(False)
            self.vc_controls.show()
            self.pc_controls.hide()
        else:
            self.vc_button.setChecked(False)
            self.pc_button.setChecked(True)
            self.vc_controls.hide()
            self.pc_controls.show()

    def set_resp_rate(self, value):
        self.resp_rate = value
        self.labels["FR"].setText(f"FR: {value} rpm")
        self.update_animation_speed()

    def set_tidal_volume(self, value):
        self.tidal_volume = value
        self.labels["Vt"].setText(f"Vt: {value} mL")

    def set_peep(self, value):
        self.peep = value
        self.labels["PEEP"].setText(f"PEEP: {value} cmH₂O")

    def set_peak_pressure(self, value):
        self.peak_pressure = value
        self.labels["PIP"].setText(f"PIP: {value} cmH₂O")

    def set_ie_ratio(self, value):
        self.ie_ratio = round(value, 1)
        self.labels["I:E"].setText(f"I:E: 1:{self.ie_ratio}")

    def set_pressure_support(self, value):
        self.pressure_support = value
        self.peak_pressure = self.peep + value
        self.labels["PIP"].setText(f"PIP: {self.peak_pressure} cmH₂O")

    def set_plateau_time(self, value):
        self.plateau_time = value

    def set_resistance(self, value):
        self.resistance = value

    def set_compliance(self, value):
        self.compliance = value

    def start_simulation(self):
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_graphs)
        self.update_animation_speed()

    def update_animation_speed(self):
        if hasattr(self, 'timer'):
            self.timer.stop()
        min_interval = 10
        max_interval = 100
        interval = max(min_interval, min(max_interval, int(1000 / self.resp_rate)))
        self.timer.start(interval)

    def enter_wait_mode(self):
        # Detener la simulación
        self.waiting = True
        if hasattr(self, 'timer'):
            self.timer.stop()
        # Mostrar el diálogo de espera
        wait_dialog = WaitDialog(self)
        wait_dialog.exec_()
        # Al cerrar el diálogo, reanudar la simulación y reiniciar las gráficas
        self.waiting = False
        self.reset_graph_buffers()
        self.update_animation_speed()

    def reset_graph_buffers(self):
        # Reinicia los buffers de las gráficas (efecto de reinicio visual)
        self.time_index = 0
        self.last_t_segment = 0
        self.segment_pressure_data[:] = np.nan
        self.segment_flow_data[:] = np.nan
        self.segment_volume_data[:] = np.nan

    def toggle_freeze(self):
        self.frozen = not getattr(self, 'frozen', False)
        if self.frozen:
            self.freeze_button.setText("Descongelar")
        else:
            self.freeze_button.setText("Congelar")

    def open_ajuste_dialog(self):
        # Guarda el estado actual de la forma de onda
        current_waveform = getattr(self, "waveform_style", "línea")
        dialog = AjusteDialog(self, current_waveform=current_waveform)
        result = dialog.exec_()
        if result == QtWidgets.QDialog.Accepted:
            # Si el usuario guarda, aplica el cambio SIN reiniciar la simulación ni las gráficas
            new_style = dialog.get_waveform_style()
            self.set_waveform_style(new_style)
            self.waveform_style = new_style
            # self.reset_graph_buffers()  # <-- Elimina o comenta esta línea
        # Si anula, no se hace nada y la simulación sigue igual

    def set_waveform_style(self, style):
        if style == "línea":
            self.pressure_curve.setFillLevel(None)
            self.flow_curve.setFillLevel(None)
            self.volume_curve.setFillLevel(None)
            self.pressure_curve.setBrush(None)
            self.flow_curve.setBrush(None)
            self.volume_curve.setBrush(None)
            self.pressure_curve.setPen(pg.mkPen(color=(255, 255, 0), width=2))
            self.flow_curve.setPen(pg.mkPen(color=(255, 0, 255), width=2))
            self.volume_curve.setPen(pg.mkPen(color=(0, 255, 0), width=2))
        elif style == "sólida":
            # Colorea el área bajo la curva con mayor opacidad y color llamativo
            self.pressure_curve.setFillLevel(0)
            self.flow_curve.setFillLevel(0)
            self.volume_curve.setFillLevel(0)
            self.pressure_curve.setBrush(pg.mkBrush(255, 255, 0, 180))   # Amarillo intenso
            self.flow_curve.setBrush(pg.mkBrush(255, 0, 255, 180))       # Magenta intenso
            self.volume_curve.setBrush(pg.mkBrush(0, 255, 0, 180))       # Verde intenso
            self.pressure_curve.setPen(pg.mkPen(color=(255, 255, 0), width=2))
            self.flow_curve.setPen(pg.mkPen(color=(255, 0, 255), width=2))
            self.volume_curve.setPen(pg.mkPen(color=(0, 255, 0), width=2))
        self.waveform_style = style  # Solo actualiza el atributo, no te llames a ti mismo

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = ParamDialog()
    if dialog.exec_() == QtWidgets.QDialog.Accepted:
        params = dialog.get_params()
        simulator = VentilatorSimulator()
        simulator.resp_rate = params["resp_rate"]
        simulator.tidal_volume = params["tidal_volume"]
        simulator.peep = params["peep"]
        simulator.peak_pressure = params["peak_pressure"]
        simulator.ie_ratio = params["ie_ratio"]
        simulator.pressure_support = params["pressure_support"]
        simulator.plateau_time = params["plateau_time"]
        simulator.resistance = params["resistance"]
        simulator.compliance = params["compliance"]
        simulator.labels["FR"].setText(f"FR: {params['resp_rate']} rpm")
        simulator.labels["Vt"].setText(f"Vt: {params['tidal_volume']} mL")
        simulator.labels["PEEP"].setText(f"PEEP: {params['peep']} cmH₂O")
        simulator.labels["PIP"].setText(f"PIP: {params['peak_pressure']} cmH₂O")
        simulator.labels["I:E"].setText(f"I:E: 1:{params['ie_ratio']}")
        simulator.v_tidal_spin.setValue(params["tidal_volume"])
        simulator.pip_spin.setValue(params["peak_pressure"])
        simulator.p_support_spin.setValue(params["pressure_support"])
        simulator.plat_time_spin.setValue(params["plateau_time"])
        simulator.resist_spin.setValue(params["resistance"])
        simulator.compl_spin.setValue(params["compliance"])
        simulator.show()
        sys.exit(app.exec_())
