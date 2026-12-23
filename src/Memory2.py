import tkinter as tk
from tkinter import ttk

import os
import subprocess

from .Config import Config
from .Performance import Performance
from .MainWindow import MainWindow
from . import Common
from . import Libsysmon

_tr = Config._tr


class Memory:

    def __init__(self):

        self.name = "Memory"

        self.tab_gui()

        self.initial_already_run = 0


    def tab_gui(self):
        """
        Generate tab GUI.
        """

        self.tab_frame = ttk.Frame(MainWindow.memory_tab_main_frame)
        self.tab_frame.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        self.tab_frame.columnconfigure(0, weight=1)
        self.tab_frame.rowconfigure(1, weight=1)

        self.tab_title_frame()

        self.da_frame()

        self.information_frame()


    def tab_title_frame(self):
        """
        Generate tab name, device name labels.
        """

        # Grid (tab title)
        frame = ttk.Frame(self.tab_frame)
        frame.grid(row=0, column=0, sticky="new", padx=0, pady=(0, 10))
        """frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)"""

        # Label (Memory)
        label = Common.tab_title_label(frame, _tr("Memory"))

        # Label (device vendor-model label)
        self.device_vendor_model_label = Common.device_vendor_model_label(frame)

        # Label (device kernel name)
        self.device_kernel_name_label = Common.device_kernel_name_label(frame)


    def da_frame(self):
        """
        Generate tab drawingarea and related information labels.
        """

        # Frame (drawingarea)
        frame = ttk.Frame(self.tab_frame)
        frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=(0, 10))
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)

        # Label (drawingarea upper-left)
        self.da_upper_left_label = Common.da_upper_lower_label(frame, _tr("RAM Usage"))
        self.da_upper_left_label.grid(row=0, column=0, sticky="w")

        # Label (drawingarea upper-right)
        label = Common.da_upper_lower_label(frame, "100%")
        label.grid(row=0, column=1, sticky="e")

        # Label (for showing graphics)
        self.da_memory_usage = Common.drawingarea(frame, "da_memory_usage")
        self.da_memory_usage.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=0, pady=0)

        # Label (drawingarea lower-right)
        label = Common.da_upper_lower_label(frame, "0")
        label.grid(row=2, column=1, sticky="e")


    def information_frame(self):
        """
        Generate performance/information labels.
        """

        # Frame (performance/information labels)
        performance_info_grid = ttk.Frame(self.tab_frame)
        performance_info_grid.grid(row=2, column=0, sticky="nsew", padx=0, pady=0)
        performance_info_grid.columnconfigure((0, 1), weight=1, uniform="equal")
        #performance_info_grid.rowconfigure((0, 1, 2), weight=1, uniform="equal")
        #performance_info_grid.rowconfigure(0, weight=1)

        # Label - Title (RAM)
        label = Common.bold_label(performance_info_grid, _tr("RAM"))
        label.grid(row=0, column=0, sticky="w", padx=(0, 15), pady=5)

        # Styled information widgets (Used and Available)
        # Frame (Used and Available)
        _frame, self.ram_used_label, self.ram_available_label = Common.styled_information_scrolledwindow(performance_info_grid, _tr("Used"), None, _tr("Available"), None)
        _frame.grid(row=1, column=0, sticky="nsew", padx=(0, 15), pady=(0, 5))

        # Frame (lower left information labels)
        frame = ttk.Frame(performance_info_grid)
        frame.grid(row=2, column=0, sticky="nsew", padx=(0, 15), pady=0)
        frame.columnconfigure((0, 1), weight=1, uniform="equal")
        frame.rowconfigure((0, 1, 2), weight=1, uniform="equal")

        # Label (Capacity)
        label = Common.static_information_label(frame, _tr("Capacity") + ":")
        label.grid(row=0, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Capacity)
        self.ram_capacity_label = Common.dynamic_information_label(frame)
        self.ram_capacity_label.grid(row=0, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label (Free)
        label = Common.static_information_label(frame, _tr("Free") + ":")
        label.grid(row=1, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Free)
        self.ram_free_label = Common.dynamic_information_label(frame)
        self.ram_free_label.grid(row=1, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label (Cached)
        label = Common.static_information_label(frame, _tr("Cached") + ":")
        label.grid(row=2, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Cached)
        self.ram_cached_label = Common.dynamic_information_label(frame)
        self.ram_cached_label.grid(row=2, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label (Hardware)
        label = Common.static_information_label(frame, _tr("Hardware") + ":")
        label.grid(row=3, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Show...)
        self.ram_hardware_label = Common.clickable_label(frame, self.on_details_label_released)
        self.ram_hardware_label.grid(row=3, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label - Title (Swap)
        label = Common.bold_label(performance_info_grid, _tr("Swap"))
        label.grid(row=0, column=1, sticky="w", padx=(15, 0), pady=5)

        # Styled information widgets (Used and Free)
        # Frame (Used and Free)
        _frame, self.swap_used_label, self.swap_free_label = Common.styled_information_scrolledwindow(performance_info_grid, _tr("Used"), None, _tr("Free"), None)
        _frame.grid(row=1, column=1, sticky="nsew", padx=(15, 0), pady=(0, 5))

        # Frame (lower right information labels)
        frame = ttk.Frame(performance_info_grid)
        frame.grid(row=2, column=1, sticky="nsew", padx=(15, 0), pady=0)
        frame.columnconfigure((0, 1), weight=1, uniform="equal")
        frame.rowconfigure((0, 1, 2), weight=1, uniform="equal")

        # Label (Used (swap percent))
        label = Common.static_information_label(frame, _tr("Used") + ":")
        label.grid(row=0, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label and DrawingArea (Used (swap percent))
        frame_label_and_da = ttk.Frame(frame)
        frame_label_and_da.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        # Moving widgets problem is fixed by using the following configurations.
        frame_label_and_da.columnconfigure((0,1), weight=2, uniform="equal")
        frame_label_and_da.columnconfigure(1, weight=1)
        # DrawingArea (Used (swap percent))
        self.da_swap_usage = ttk.Label(frame_label_and_da)
        self.da_swap_usage.grid(row=0, column=0, sticky="nsew", padx=0, pady=2)
        # Label (Used (swap percent))
        self.swap_used_percent_label = Common.dynamic_information_label(frame_label_and_da)
        self.swap_used_percent_label.grid(row=0, column=1, sticky="e", padx=(4, 0), pady=(0, 4))

        # Label (Capacity (swap))
        label = Common.static_information_label(frame, _tr("Capacity") + ":")
        label.grid(row=1, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Capacity (swap))
        self.swap_capacity_label = Common.dynamic_information_label(frame)
        self.swap_capacity_label.grid(row=1, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label (Cached (swap))
        label = Common.static_information_label(frame, _tr("Cached") + ":")
        label.grid(row=2, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Cached (swap))
        self.swap_cached_label = Common.dynamic_information_label(frame)
        self.swap_cached_label.grid(row=2, column=1, sticky="w", padx=(4, 0), pady=(0, 4))

        # Label (Details (swap))
        label = Common.static_information_label(frame, _tr("Details") + ":")
        label.grid(row=3, column=0, sticky="w", padx=0, pady=(0, 4))
        # Label (Show... (swap))
        self.swap_details_label = Common.clickable_label(frame, self.on_details_label_released)
        self.swap_details_label.grid(row=3, column=1, sticky="w", padx=(4, 0), pady=(0, 4))


    def on_details_label_released(self, event):
        """
        Show RAM hardware window or swap details window.
        """

        widget = event.widget

        # Show RAM hardware window
        if widget == self.ram_hardware_label:
            memory_ram_hardware_info = Libsysmon.get_ram_hardware_info()
            self.ram_hardware_window_gui(memory_ram_hardware_info)

        # Show swap details window
        if widget == self.swap_details_label:
            memory_swap_details_info = Libsysmon.get_swap_details_info()
            self.swap_details_window_gui(memory_swap_details_info)
            self.swap_details_update()


    def ram_hardware_window_gui(self, memory_ram_hardware_info):
        """
        RAM hardware window GUI.
        """

        # Window
        self.ram_hardware_window, frame2 = Common.window(MainWindow.main_window, _tr("Physical RAM"))

        # Canvas (for scrollable Label)
        canvas2 = tk.Canvas(frame2)
        canvas2.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Canvas (for scrollable Label)
        canvas = tk.Canvas(canvas2, width=330, height=500)
        canvas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Frame (for scrollable Label)
        frame = tk.Frame(canvas)
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Scrollbar (for scrollable Label)
        scrollbar_vertical = ttk.Scrollbar(canvas2, orient="vertical", command=canvas.yview)
        scrollbar_vertical.grid(row=0, column=1, sticky="ns", padx=0, pady=0)
        scrollbar_horizontal = ttk.Scrollbar(canvas2, orient="horizontal", command=canvas.xview)
        scrollbar_horizontal.grid(row=1, column=0, sticky="ew", padx=0, pady=0)
        canvas['yscrollcommand'] = scrollbar_vertical.set
        canvas['xscrollcommand'] = scrollbar_horizontal.set

        canvas.create_window((0, 0), window=frame, anchor="nw")
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))


        # Label (Maximum Capacity)
        label = Common.static_information_label(frame, text=_tr("Maximum Capacity"))
        label.grid(row=0, column=0, sticky="nsew", padx=0, pady=4)
        # Label (Maximum Capacity)
        label = Common.static_information_label(frame, text=":")
        label.grid(row=0, column=1, sticky="nsew", padx=5, pady=4)
        # Label (Maximum Capacity)
        self.maximum_capacity = Common.dynamic_information_label(frame)
        self.maximum_capacity.grid(row=0, column=2, sticky="nsew", padx=0, pady=4)

        # Label (Number Of Devices)
        label = Common.static_information_label(frame, text=_tr("Number Of Devices"))
        label.grid(row=1, column=0, sticky="nsew", padx=0, pady=4)
        # Label (Number Of Devices)
        label = Common.static_information_label(frame, text=":")
        label.grid(row=1, column=1, sticky="nsew", padx=5, pady=4)
        # Label (Number Of Devices)
        self.number_of_devices = Common.dynamic_information_label(frame)
        self.number_of_devices.grid(row=1, column=2, sticky="nsew", padx=0, pady=4)


        maximum_capacity = memory_ram_hardware_info["maximum_capacity"]
        number_of_devices = memory_ram_hardware_info["number_of_devices"]

        self.maximum_capacity.config(text=maximum_capacity)
        self.number_of_devices.config(text=number_of_devices)


        for i in range(int(memory_ram_hardware_info["number_of_devices"])):

            separator = ttk.Separator(frame, orient="horizontal")
            separator.grid(row=i*8+2, column=0, columnspan=3, sticky="nsew", padx=0, pady=30)

            # Label (Capacity)
            label = Common.static_information_label(frame, text=_tr("Capacity"))
            label.grid(row=i*8+3, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Capacity)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+3, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Capacity)
            self.memory_size = Common.dynamic_information_label(frame)
            self.memory_size.grid(row=i*8+3, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Type)
            label = Common.static_information_label(frame, text=_tr("Type"))
            label.grid(row=i*8+4, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Type)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+4, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Type)
            self.memory_type = Common.dynamic_information_label(frame)
            self.memory_type.grid(row=i*8+4, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Speed)
            label = Common.static_information_label(frame, text=_tr("Speed"))
            label.grid(row=i*8+5, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Speed)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+5, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Speed)
            self.memory_speed = Common.dynamic_information_label(frame)
            self.memory_speed.grid(row=i*8+5, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Manufacturer)
            label = Common.static_information_label(frame, text=_tr("Manufacturer"))
            label.grid(row=i*8+6, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Manufacturer)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+6, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Manufacturer)
            self.memory_manufacturer = Common.dynamic_information_label(frame)
            self.memory_manufacturer.grid(row=i*8+6, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Form Factor)
            label = Common.static_information_label(frame, text=_tr("Form Factor"))
            label.grid(row=i*8+7, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Form Factor)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+7, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Form Factor)
            self.memory_form_factor = Common.dynamic_information_label(frame)
            self.memory_form_factor.grid(row=i*8+7, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Locator)
            label = Common.static_information_label(frame, text=_tr("Locator"))
            label.grid(row=i*8+8, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Locator)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+8, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Locator)
            self.memory_locator = Common.dynamic_information_label(frame)
            self.memory_locator.grid(row=i*8+8, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Bank Locator)
            label = Common.static_information_label(frame, text=_tr("Bank Locator"))
            label.grid(row=i*8+9, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Bank Locator)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*8+9, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Bank Locator)
            self.memory_bank_locator = Common.dynamic_information_label(frame)
            self.memory_bank_locator.grid(row=i*8+9, column=2, sticky="nsew", padx=0, pady=4)


            memory_size = memory_ram_hardware_info["slot" + str(i)]["memory_size"]
            memory_form_factor = memory_ram_hardware_info["slot" + str(i)]["memory_form_factor"]
            memory_locator = memory_ram_hardware_info["slot" + str(i)]["memory_locator"]
            memory_bank_locator = memory_ram_hardware_info["slot" + str(i)]["memory_bank_locator"]
            memory_type = memory_ram_hardware_info["slot" + str(i)]["memory_type"]
            memory_speed = memory_ram_hardware_info["slot" + str(i)]["memory_speed"]
            memory_manufacturer = memory_ram_hardware_info["slot" + str(i)]["memory_manufacturer"]

            self.memory_size.config(text=memory_size)
            self.memory_form_factor.config(text=memory_form_factor)
            self.memory_locator.config(text=memory_locator)
            self.memory_bank_locator.config(text=memory_bank_locator)
            self.memory_type.config(text=memory_type)
            self.memory_speed.config(text=memory_speed)
            self.memory_manufacturer.config(text=memory_manufacturer)





    def swap_details_text(self, memory_swap_details_info):

        memory_swap_details_text = "-"

        for swap in memory_swap_details_info:
            swap_name = memory_swap_details_info[swap]["swap_name"]
            swap_type = memory_swap_details_info[swap]["swap_type"]
            swap_size = memory_swap_details_info[swap]["swap_size"]
            swap_used = memory_swap_details_info[swap]["swap_used"]
            swap_priority = memory_swap_details_info[swap]["swap_priority"]

            memory_swap_details_text = memory_swap_details_text + "\n" + _tr("Name") + " :    " + swap_name
            memory_swap_details_text = memory_swap_details_text + "\n" + _tr("Type") + " :    " + swap_type
            memory_swap_details_text = memory_swap_details_text + "\n" + _tr("Capacity") + " :    " + str(swap_size)
            memory_swap_details_text = memory_swap_details_text + "\n" + _tr("Used") + " :    " + str(swap_used)
            memory_swap_details_text = memory_swap_details_text + "\n" + _tr("Priority") + " :    " + swap_priority
            memory_swap_details_text = memory_swap_details_text + "\n"
            memory_swap_details_text = memory_swap_details_text + "\n" + "- - - - - - - - - - - - - - - - - - - - - - - - - - - - - -" + "\n"

        return memory_swap_details_text




    def swap_details_window_gui(self, memory_swap_details_info):
        """
        Swap details window GUI.
        """





        memory_swap_details_text = self.swap_details_text(memory_swap_details_info)






        # Window
        self.swap_details_window, frame = Common.window(MainWindow.main_window, _tr("Swap Memory"))

        # Text
        self.swap_details_win_label = tk.Text(frame, font=Common.font_system)
        self.swap_details_win_label.delete(1.0, "end")
        self.swap_details_win_label.insert(1.0, "--")
        self.swap_details_win_label.configure(relief="flat")
        self.swap_details_win_label.configure(state="disabled")
        self.swap_details_win_label.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        # Scrollbar (Text)
        scrollbar_vertical = ttk.Scrollbar(frame, orient="vertical", command=self.swap_details_win_label.yview)
        scrollbar_vertical.grid(row=0, column=1, sticky="ns", padx=0, pady=0)
        scrollbar_horizontal = ttk.Scrollbar(frame, orient="horizontal", command=self.swap_details_win_label.xview)
        scrollbar_horizontal.grid(row=1, column=0, sticky="ew", padx=0, pady=0)
        self.swap_details_win_label['yscrollcommand'] = scrollbar_vertical.set
        self.swap_details_win_label['xscrollcommand'] = scrollbar_horizontal.set










    def swap_details_window_gui2(self, memory_swap_details_info):
        """
        Swap details window GUI.
        """

        performance_memory_data_precision = Config.performance_memory_data_precision
        performance_memory_data_unit = Config.performance_memory_data_unit

        # Window
        self.swap_details_window, frame2 = Common.window(MainWindow.main_window, _tr("Swap Memory"))

        # Canvas (for scrollable Label)
        canvas2 = tk.Canvas(frame2)
        canvas2.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Canvas (for scrollable Label)
        canvas = tk.Canvas(canvas2, width=330, height=500)
        canvas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Frame (for scrollable Label)
        frame = tk.Frame(canvas)
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Scrollbar (for scrollable Label)
        scrollbar_vertical = ttk.Scrollbar(canvas2, orient="vertical", command=canvas.yview)
        scrollbar_vertical.grid(row=0, column=1, sticky="ns", padx=0, pady=0)
        scrollbar_horizontal = ttk.Scrollbar(canvas2, orient="horizontal", command=canvas.xview)
        scrollbar_horizontal.grid(row=1, column=0, sticky="ew", padx=0, pady=0)
        canvas['yscrollcommand'] = scrollbar_vertical.set
        canvas['xscrollcommand'] = scrollbar_horizontal.set

        canvas.create_window((0, 0), window=frame, anchor="nw")
        frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))


        # Label (Number Of Devices)
        label = Common.static_information_label(frame, text=_tr("Number Of Devices"))
        label.grid(row=0, column=0, sticky="nsew", padx=0, pady=4)
        # Label (Number Of Devices)
        label = Common.static_information_label(frame, text=":")
        label.grid(row=0, column=1, sticky="nsew", padx=5, pady=4)
        # Label (Number Of Devices)
        self.number_of_devices = Common.dynamic_information_label(frame)
        self.number_of_devices.grid(row=0, column=2, sticky="nsew", padx=0, pady=4)


        number_of_devices = len(memory_swap_details_info)

        self.number_of_devices.config(text=number_of_devices)


        for i, name in enumerate(memory_swap_details_info):

            separator = ttk.Separator(frame, orient="horizontal")
            separator.grid(row=i*6+1, column=0, columnspan=3, sticky="nsew", padx=0, pady=30)

            # Label (Name)
            label = Common.static_information_label(frame, text=_tr("Name"))
            label.grid(row=i*6+2, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Name)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*6+2, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Name)
            self.swap_name = Common.dynamic_information_label(frame)
            self.swap_name.grid(row=i*6+2, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Type)
            label = Common.static_information_label(frame, text=_tr("Type"))
            label.grid(row=i*6+3, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Type)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*6+3, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Type)
            self.swap_type = Common.dynamic_information_label(frame)
            self.swap_type.grid(row=i*6+3, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Capacity)
            label = Common.static_information_label(frame, text=_tr("Capacity"))
            label.grid(row=i*6+4, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Capacity)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*6+4, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Capacity)
            self.swap_size = Common.dynamic_information_label(frame)
            self.swap_size.grid(row=i*6+4, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Used)
            label = Common.static_information_label(frame, text=_tr("Used"))
            label.grid(row=i*6+5, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Used)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*6+5, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Used)
            self.swap_used = Common.dynamic_information_label(frame)
            self.swap_used.grid(row=i*6+5, column=2, sticky="nsew", padx=0, pady=4)

            # Label (Priority)
            label = Common.static_information_label(frame, text=_tr("Priority"))
            label.grid(row=i*6+6, column=0, sticky="nsew", padx=0, pady=4)
            # Label (Priority)
            label = Common.static_information_label(frame, text=":")
            label.grid(row=i*6+6, column=1, sticky="nsew", padx=5, pady=4)
            # Label (Priority)
            self.swap_priority = Common.dynamic_information_label(frame)
            self.swap_priority.grid(row=i*6+6, column=2, sticky="nsew", padx=0, pady=4)


            swap_name = memory_swap_details_info[name]["swap_name"]
            swap_type = memory_swap_details_info[name]["swap_type"]
            swap_size = memory_swap_details_info[name]["swap_size"]
            swap_used = memory_swap_details_info[name]["swap_used"]
            swap_priority = memory_swap_details_info[name]["swap_priority"]

            self.swap_name.config(text=swap_name)
            self.swap_type.config(text=swap_type)
            self.swap_size.config(text=Libsysmon.data_unit_converter("data", "none", swap_size, performance_memory_data_unit, performance_memory_data_precision))
            self.swap_used.config(text=Libsysmon.data_unit_converter("data", "none", swap_used, performance_memory_data_unit, performance_memory_data_precision))
            self.swap_priority.config(text=swap_priority)


    def swap_details_update(self, *args):
        """
        Update swap memory information on the swap details window.
        """

        memory_swap_details_info = memory_swap_details_info = Libsysmon.get_swap_details_info()
        memory_swap_details_text = self.swap_details_text(memory_swap_details_info)

        #memory_swap_details_info = Libsysmon.get_swap_details_info()
        if memory_swap_details_text == {}:
            memory_swap_details_text = "-"

        self.swap_details_win_label.configure(state="normal")
        self.swap_details_win_label.delete(1.0, "end")
        self.swap_details_win_label.insert(1.0, memory_swap_details_text)
        self.swap_details_win_label.configure(state="disabled")

        self.swap_details_window.after(int(Config.update_interval*1000), self.swap_details_update)


    def initial_func(self):
        """
        Initial code which which is not wanted to be run in every loop.
        """

        # List for language translation
        memory_swap_details_text_list = [_tr("Partition"), _tr("File")]

        total_physical_ram = Libsysmon.get_physical_ram()

        physical_memory_translation_list = [_tr("Maximum Capacity"), _tr("Number Of Devices"), _tr("Capacity"), _tr("Type"), 
                                            _tr("Speed"), _tr("Manufacturer"), _tr("Form Factor"), _tr("Locator"), _tr("Bank Locator")]

        swap_memory_translation_list = [_tr("Name"), _tr("Type"), _tr("Capacity"), _tr("Used"), _tr("Priority")]

        # Set Memory tab label texts by using information get
        if total_physical_ram != "-":
            self.device_vendor_model_label.config(text=_tr("Physical RAM") + ": " + str(Libsysmon.data_unit_converter("data", "none", total_physical_ram, 0, 1)))
        else:
            self.device_vendor_model_label.config(text=_tr("RAM") + " - " + _tr("Capacity") + ": " + str(Libsysmon.data_unit_converter("data", "none", ram_total, 0, 1)))

        self.initial_already_run = 1


    def loop_func(self):
        """
        Get and show information on the GUI on every loop.
        """

        if self.initial_already_run == 0:
            self.initial_func()

        memory_info = Libsysmon.get_memory_info()

        ram_used = memory_info["ram_used"]
        ram_usage_percent = Performance.ram_usage_percent
        ram_available = memory_info["ram_available"]
        ram_free = memory_info["ram_free"]
        ram_total = memory_info["ram_total"]
        ram_cached = memory_info["ram_cached"]

        self.swap_usage_percent = Performance.swap_usage_percent
        swap_used = memory_info["swap_used"]
        swap_free = memory_info["swap_free"]
        swap_total = memory_info["swap_total"]
        swap_cached = memory_info["swap_cached"]


        performance_memory_data_precision = Config.performance_memory_data_precision
        performance_memory_data_unit = Config.performance_memory_data_unit

        Performance.performance_line_charts_draw(self.da_memory_usage, "da_memory_usage")
        Performance.performance_bar_charts_draw(self.da_swap_usage, "da_swap_usage")


        # Set and update Memory tab label texts by using information get
        self.device_kernel_name_label.config(text=_tr("Swap Memory") + ": " + str(Libsysmon.data_unit_converter("data", "none", swap_total, 0, 1)))
        self.ram_used_label.config(text=f'{Libsysmon.data_unit_converter("data", "none", ram_used, performance_memory_data_unit, performance_memory_data_precision)}  ( {ram_usage_percent[-1]:.0f}% )')
        self.ram_available_label.config(text=Libsysmon.data_unit_converter("data", "none", ram_available, performance_memory_data_unit, performance_memory_data_precision))
        self.ram_capacity_label.config(text=Libsysmon.data_unit_converter("data", "none", ram_total, performance_memory_data_unit, performance_memory_data_precision))
        self.ram_free_label.config(text=Libsysmon.data_unit_converter("data", "none", ram_free, performance_memory_data_unit, performance_memory_data_precision))
        self.ram_cached_label.config(text=Libsysmon.data_unit_converter("data", "none", ram_cached, performance_memory_data_unit, performance_memory_data_precision))
        self.swap_used_label.config(text=f'{Libsysmon.data_unit_converter("data", "none", swap_used, performance_memory_data_unit, performance_memory_data_precision)}  ( {self.swap_usage_percent[-1]:.0f}% )')
        self.swap_used_percent_label.config(text=f'{self.swap_usage_percent[-1]:.0f}%')
        self.swap_free_label.config(text=Libsysmon.data_unit_converter("data", "none", swap_free, performance_memory_data_unit, performance_memory_data_precision))
        self.swap_capacity_label.config(text=Libsysmon.data_unit_converter("data", "none", swap_total, performance_memory_data_unit, performance_memory_data_precision))
        self.swap_cached_label.config(text=Libsysmon.data_unit_converter("data", "none", swap_cached, performance_memory_data_unit, performance_memory_data_precision))


Memory = Memory()

