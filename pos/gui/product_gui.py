from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.invalid_product_exception import InvalidProductException
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton, QMessageBox, QTableView,
                             QHeaderView, QFormLayout, QGroupBox)

class ProductGUI(QWidget):
    """Product management widget handling all product user stories US03-US08."""

    def __init__(self, controller):
        """Initialize ProductGUI with a controller instance.
        
        Args:
            controller: The Controller object to call product methods on.
        """
        super().__init__()
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        """Build the product management UI layout."""
        layout = QVBoxLayout(self)
        layout.setSpacing(10)
        layout.setContentsMargins(10, 10, 10, 10)

        # --- Create Product (US04) ---
        create_group = QGroupBox("Create Product (US04)")
        create_layout = QFormLayout()
        self.create_upc = QLineEdit()
        self.create_desc = QLineEdit()
        self.create_price = QLineEdit()
        create_layout.addRow("UPC:", self.create_upc)
        create_layout.addRow("Description:", self.create_desc)
        create_layout.addRow("Price:", self.create_price)
        create_btn = QPushButton("Create Product")
        create_btn.clicked.connect(self.create_product)
        create_layout.addRow(create_btn)
        create_group.setLayout(create_layout)
        layout.addWidget(create_group)

        # --- Search by UPC (US03) ---
        search_group = QGroupBox("Search Product by UPC (US03)")
        search_layout = QHBoxLayout()
        self.search_upc = QLineEdit()
        self.search_upc.setPlaceholderText("Enter UPC")
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_product)
        search_layout.addWidget(self.search_upc)
        search_layout.addWidget(search_btn)
        self.search_result = QLabel("")
        search_group.setLayout(QVBoxLayout())
        search_group.layout().addLayout(search_layout)
        search_group.layout().addWidget(self.search_result)
        layout.addWidget(search_group)

        # --- Retrieve by name (US05) + List all (US08) ---
        list_group = QGroupBox("List / Retrieve Products (US05, US08)")
        list_layout = QVBoxLayout()
        filter_row = QHBoxLayout()
        self.filter_text = QLineEdit()
        self.filter_text.setPlaceholderText("Filter by description (leave empty for all)")
        retrieve_btn = QPushButton("Retrieve")
        retrieve_btn.clicked.connect(self.retrieve_products)
        list_btn = QPushButton("List All")
        list_btn.clicked.connect(self.list_products)
        filter_row.addWidget(self.filter_text)
        filter_row.addWidget(retrieve_btn)
        filter_row.addWidget(list_btn)
        list_layout.addLayout(filter_row)
        self.product_table = QTableView()
        self.product_table.setMinimumHeight(150)
        self.product_model = QStandardItemModel()
        self.product_model.setHorizontalHeaderLabels(["UPC", "Description", "Price"])
        self.product_table.setModel(self.product_model)
        self.product_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.product_table.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        self.product_table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        list_layout.addWidget(self.product_table)
        list_group.setLayout(list_layout)
        layout.addWidget(list_group)

        # --- Update Product (US06) ---
        update_group = QGroupBox("Update Product (US06)")
        update_layout = QFormLayout()
        self.update_old_upc = QLineEdit()
        self.update_new_upc = QLineEdit()
        self.update_desc = QLineEdit()
        self.update_price = QLineEdit()
        update_layout.addRow("Old UPC:", self.update_old_upc)
        update_layout.addRow("New UPC:", self.update_new_upc)
        update_layout.addRow("New Description:", self.update_desc)
        update_layout.addRow("New Price:", self.update_price)
        update_btn = QPushButton("Update Product")
        update_btn.clicked.connect(self.update_product)
        update_layout.addRow(update_btn)
        update_group.setLayout(update_layout)
        layout.addWidget(update_group)

        # --- Delete Product (US07) ---
        delete_group = QGroupBox("Delete Product (US07)")
        delete_layout = QHBoxLayout()
        self.delete_upc = QLineEdit()
        self.delete_upc.setPlaceholderText("Enter UPC to delete")
        delete_btn = QPushButton("Delete Product")
        delete_btn.clicked.connect(self.delete_product)
        delete_layout.addWidget(self.delete_upc)
        delete_layout.addWidget(delete_btn)
        delete_group.setLayout(delete_layout)
        layout.addWidget(delete_group)

    def create_product(self):
        """Call controller.create_product and show result (US04)."""
        try:
            upc = self.create_upc.text().strip()
            desc = self.create_desc.text().strip()
            price = float(self.create_price.text().strip())
            self.controller.create_product(upc, desc, price)
            QMessageBox.information(self, "Success", f"Product '{upc}' created.")
            self.create_upc.clear()
            self.create_desc.clear()
            self.create_price.clear()
        except (IllegalAccessException, IllegalOperationException) as e:
            QMessageBox.warning(self, "Error", str(e))
        except ValueError:
            QMessageBox.warning(self, "Error", "Price must be a number.")

    def search_product(self):
        """Call controller.search_product and display result (US03)."""
        try:
            upc = self.search_upc.text().strip()
            product = self.controller.search_product(upc)
            if product:
                self.search_result.setText(f"UPC: {product.upc}  |  {product.description}  |  ${product.price:.2f}")
            else:
                self.search_result.setText("Product not found.")
        except IllegalAccessException as e:
            QMessageBox.warning(self, "Error", str(e))

    def list_products(self):
        """Call controller.list_products and populate QTableView (US08)."""
        try:
            products = self.controller.list_products()
            self._populate_table(products)
        except IllegalAccessException as e:
            QMessageBox.warning(self, "Error", str(e))

    def retrieve_products(self):
        """Call controller.retrieve_products and populate QTableView (US05)."""
        try:
            text = self.filter_text.text().strip()
            products = self.controller.retrieve_products(text)
            self._populate_table(products)
        except IllegalAccessException as e:
            QMessageBox.warning(self, "Error", str(e))

    def _populate_table(self, products):
        """Populate the product QTableView with a list of products.
        
        Args:
            products: List of Product objects to display.
        """
        self.product_model.setRowCount(0)
        for p in products:
            row = [QStandardItem(p.upc),
                   QStandardItem(p.description),
                   QStandardItem(f"{p.price:.2f}")]
            self.product_model.appendRow(row)

    def update_product(self):
        """Call controller.update_product with form inputs (US06)."""
        try:
            old_upc = self.update_old_upc.text().strip()
            new_upc = self.update_new_upc.text().strip()
            desc = self.update_desc.text().strip()
            price = float(self.update_price.text().strip())
            self.controller.update_product(old_upc, new_upc, desc, price)
            QMessageBox.information(self, "Success", f"Product '{old_upc}' updated.")
            self.update_old_upc.clear()
            self.update_new_upc.clear()
            self.update_desc.clear()
            self.update_price.clear()
        except (IllegalAccessException, IllegalOperationException) as e:
            QMessageBox.warning(self, "Error", str(e))
        except ValueError:
            QMessageBox.warning(self, "Error", "Price must be a number.")

    def delete_product(self):
        """Call controller.delete_product for given UPC (US07)."""
        try:
            upc = self.delete_upc.text().strip()
            confirm = QMessageBox.question(self, "Confirm", f"Delete product '{upc}'?")
            if confirm == QMessageBox.StandardButton.Yes:
                self.controller.delete_product(upc)
                QMessageBox.information(self, "Success", f"Product '{upc}' deleted.")
                self.delete_upc.clear()
        except (IllegalAccessException, IllegalOperationException) as e:
            QMessageBox.warning(self, "Error", str(e))