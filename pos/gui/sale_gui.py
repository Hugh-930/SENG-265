from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.invalid_product_exception import InvalidProductException
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QMessageBox, QTableView,
                             QHeaderView, QFormLayout, QGroupBox, QPlainTextEdit)

class SaleGUI(QWidget):
    """Sale management widget handling all sale user stories US09-US12."""

    def __init__(self, controller):
        """Initialize SaleGUI with a controller instance.
        
        Args:
            controller: The Controller object to call sale methods on.
        """
        super().__init__()
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        """Build the sale management UI layout."""
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        layout.setContentsMargins(10, 10, 10, 10)

        # --- Search Sale by ID (US11) ---
        search_group = QGroupBox("Search Sale by ID (US11)")
        search_group_layout = QVBoxLayout()
        search_layout = QHBoxLayout()
        self.search_id = QLineEdit()
        self.search_id.setPlaceholderText("Enter Sale ID")
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_sale)
        self.search_result = QLineEdit("")
        self.search_result.setReadOnly(True)

        search_layout.addWidget(self.search_id)
        search_layout.addWidget(search_btn)
        search_group_layout.addLayout(search_layout)
        search_group_layout.addWidget(self.search_result)
        search_group.setLayout(search_group_layout)
        layout.addWidget(search_group)

        # --- List all sales (US12) ---
        list_group = QGroupBox("List All Sales (US12)")
        list_layout = QVBoxLayout()
        # list_retrieve = QHBoxLayout()
        list_btn = QPushButton("List All Sales")
        list_btn.clicked.connect(self.list_sales)
        # list_retrieve.addWidget(list_btn)

        self.sale_view = QTableView()
        self.sale_view.setMinimumHeight(150)
        self.sale_model = QStandardItemModel()
        self.sale_model.setHorizontalHeaderLabels(["Sale ID", "Date", "Total", "Customer Total"])
        self.sale_view.setModel(self.sale_model)
        self.sale_view.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.sale_view.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        self.sale_view.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        
        list_layout.addWidget(list_btn)
        list_layout.addWidget(self.sale_view)
        list_group.setLayout(list_layout)
        layout.addWidget(list_group)

        # --- Initiate new sale (US13) ---
        initiate_group = QGroupBox("Initiate New Sale (US13)")
        initiate_layout = QFormLayout()
        self.create_quantity = QLineEdit()
        self.create_upc = QLineEdit()
        initiate_layout.addRow("Product Quantity:", self.create_quantity)
        initiate_layout.addRow("Product UPC:", self.create_upc)

        # --- Add new sale line item to the current sale (US17) ---
        add_btn = QPushButton("Add item")
        add_btn.clicked.connect(self.add_sale)
        self.add_item_result = QLineEdit("")
        self.add_item_result.setReadOnly(True)
        initiate_layout.addRow(add_btn, self.add_item_result)

        # --- Finish current sale (US18) ---
        finish_btn = QPushButton("Finish Sale")
        finish_btn.clicked.connect(self.finish_sale)
        self.finish_result = QPlainTextEdit()
        self.finish_result.setMinimumHeight(200)
        self.finish_result.setPlaceholderText("Sale receipt will be displayed here")  
        self.finish_result.setReadOnly(True)

        # --- Cancel current sale (US14) ---
        cancel_btn = QPushButton("Cancel Sale")
        cancel_btn.clicked.connect(self.cancel_sale)

        button_row = QHBoxLayout()
        button_row.addWidget(finish_btn)
        button_row.addWidget(cancel_btn)
        initiate_layout.addRow(button_row)
        initiate_layout.addRow(self.finish_result)
        initiate_group.setLayout(initiate_layout)
        layout.addWidget(initiate_group)

        
        # --- Retrieve an existing sale receipt by sale ID (US21) ---
        retrieve_group = QGroupBox("Retrieve Sale Receipt by ID (US21)")
        retrieve_layout = QVBoxLayout()
        self.retrieve_id = QLineEdit()
        self.retrieve_id.setPlaceholderText("Enter Sale ID")
        retrieve_btn = QPushButton("Retrieve Receipt")  
        retrieve_btn.clicked.connect(self.retrieve_sale)
        self.retrieve_result = QPlainTextEdit()
        self.retrieve_result.setMinimumHeight(200)
        self.retrieve_result.setPlaceholderText("Sale receipt will be displayed here")
        self.retrieve_result.setReadOnly(True)
        retrieve_layout.addWidget(self.retrieve_id)
        retrieve_layout.addWidget(retrieve_btn)
        retrieve_layout.addWidget(self.retrieve_result)
        retrieve_group.setLayout(retrieve_layout)
        layout.addWidget(retrieve_group)

    def search_sale(self):
        """Handle search sale by ID: call controller.search_sale (US11)."""
        sale_id = int(self.search_id.text().strip())
        if not sale_id:
            QMessageBox.warning(self, "Input Error", "Please enter a Sale ID to search.")
            return
        try:
            sale = self.controller.search_sale(sale_id)
            if not sale:
                QMessageBox.information(self, "Not Found", f"No sale found with ID: {sale_id}")
                return
            result_str = f"Sale ID: {sale.id}  |  Date: {sale.date}  |  Net Sale: ${sale.total:6.2f}  |  GST (5%): ${sale.gst:6.2f}  |  PST (7%): ${sale.pst:6.2f}  |  Total: ${sale.customer_total:6.2f}"
            self.search_result.setText(result_str)
            
        except IllegalAccessException as e:
            QMessageBox.critical(self, "Access Denied", str(e))
        except IllegalOperationException as e:
            QMessageBox.critical(self, "Operation Error", str(e))
        

    def list_sales(self):
        """Handle list all sales: call controller.list_sales (US12)."""
        try:
            sales = self.controller.list_sales()
            self.sale_model.setRowCount(0)
            for sale in sales:
                row = [QStandardItem(str(sale.id)), QStandardItem(str(sale.date)), QStandardItem(f"{sale.total:.2f}"), QStandardItem(f"{sale.customer_total:.2f}")]
                self.sale_model.appendRow(row)
        except IllegalAccessException as e:
            QMessageBox.critical(self, "Access Denied", str(e))
        except IllegalOperationException as e:
            QMessageBox.critical(self, "Operation Error", str(e))
        return None
    
    def add_sale(self):
        """Handle add sale line item: Initiate if there is no current sale,call controller.add_sale_line_item (US17)."""
        try:
            if self.controller.get_current_sale() is None:
                self.controller.initiate_sale()
            
            quantity = float(self.create_quantity.text().strip())
            upc = self.create_upc.text().strip()
            sale_line_item = self.controller.add_new_sale_line_item(quantity, upc)
            registered_str = self.controller.print_sale_line_item(sale_line_item.code)
            QMessageBox.information(self, "Item Registered", f"upc:{upc} was added to the current sale")
            self.add_item_result.setText("Registered: " + registered_str)
            self.create_quantity.clear()
            self.create_upc.clear()
        except IllegalAccessException as e:
            QMessageBox.critical(self, "Access Denied", str(e))
        except IllegalOperationException as e:
            QMessageBox.critical(self, "Operation Error", str(e))
        except InvalidProductException as e:
            QMessageBox.critical(self, "Invalid Product", str(e))
        except NoCurrentSaleException as e:
            QMessageBox.critical(self, "No Current Sale", str(e))
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Please enter valid numbers for quantity and price.")

    
    def finish_sale(self):
        """Handle finish current sale: call controller.finish_current_sale (US18)."""
        confirm = QMessageBox.question(self, "Confirm Finish", "Are you sure you want to finish the current sale?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:   
            try:
                finished_sale = self.controller.finish_current_sale()
                QMessageBox.information(self, "Sale Finished", "Current sale has been concluded. See receipt below.")
                self.finish_result.setPlainText(finished_sale.get_sale_receipt())
            except IllegalAccessException as e:
                QMessageBox.critical(self, "Access Denied", str(e))
            except IllegalOperationException as e:
                QMessageBox.critical(self, "Operation Error", str(e))
            except NoCurrentSaleException as e:
                QMessageBox.critical(self, "No Current Sale", str(e))
        return None
            
    def cancel_sale(self):
        """Handle cancel current sale: call controller.cancel_current_sale (US14)."""
        confirm = QMessageBox.question(self, "Confirm Cancel", "Are you sure you want to cancel the current sale?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            try:
                self.controller.cancel_current_sale()
                QMessageBox.information(self, "Sale Canceled", "Current sale has been canceled.")
                self.create_quantity.clear()
                self.create_upc.clear()
                self.add_item_result.clear()
                self.finish_result.clear()
            except IllegalAccessException as e:
                QMessageBox.critical(self, "Access Denied", str(e))
            except IllegalOperationException as e:
                QMessageBox.critical(self, "Operation Error", str(e))
            except NoCurrentSaleException as e:
                QMessageBox.critical(self, "No Current Sale", str(e))
        return None
    
    def retrieve_sale(self):
        """Handle retrieve sale receipt by ID: call controller.search_sale and get_sale_receipt (US21)."""
        sale_id = int(self.retrieve_id.text().strip())
        if not sale_id:
            QMessageBox.warning(self, "Input Error", "Please enter a Sale ID to retrieve receipt.")
            return
        try:
            sale = self.controller.search_sale(sale_id)
            if not sale:
                QMessageBox.information(self, "Not Found", f"No sale found with ID: {sale_id}")
                return
            receipt = sale.get_sale_receipt()
            self.retrieve_result.setPlainText(receipt)
        except IllegalAccessException as e:
            QMessageBox.critical(self, "Access Denied", str(e))
        except IllegalOperationException as e:
            QMessageBox.critical(self, "Operation Error", str(e))
        except NoCurrentSaleException as e:
            QMessageBox.critical(self, "No Current Sale", str(e))