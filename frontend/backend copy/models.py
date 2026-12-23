    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    maintenance_date = Column(DateTime, default=datetime.utcnow)
    maintenance_type = Column(String(50), default="Preventive Calibration")
    description = Column(String(255), nullable=False)
    cost = Column(Float, default=250.0)
    performed_by = Column(String(100), default="Industrial Engineering Team")

    machine = relationship("Machine", back_populates="maintenance_history")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String(50), unique=True, index=True, nullable=False)
    product_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    priority = Column(String(20), default=OrderPriority.MEDIUM.value)
    deadline = Column(DateTime, nullable=False)
    status = Column(String(30), default=OrderStatus.PENDING.value)
    assigned_machine_id = Column(Integer, ForeignKey("machines.id"), nullable=True)
    material_cost = Column(Float, default=1200.0)
    labor_cost = Column(Float, default=450.0)
    energy_cost = Column(Float, default=180.0)
    machine_cost = Column(Float, default=320.0)
    total_cost = Column(Float, default=2150.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    assigned_machine = relationship("Machine", back_populates="orders")
    production_logs = relationship("ProductionLog", back_populates="order")

class ProductionLog(Base):
    __tablename__ = "production_logs"

    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=True)
    units_produced = Column(Integer, default=0)
    defective_units = Column(Integer, default=0)
    shift = Column(String(20), default="morning")
    downtime_minutes = Column(Float, default=0.0)
    downtime_reason = Column(String(255), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

    machine = relationship("Machine", back_populates="production_logs")
    order = relationship("Order", back_populates="production_logs")

class InventoryItem(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    material_name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    stock_level = Column(Float, nullable=False)
    min_threshold = Column(Float, nullable=False)
    safety_stock = Column(Float, default=80.0)
    lead_time_days = Column(Integer, default=5)
    reorder_quantity_eoq = Column(Float, default=350.0)
    unit = Column(String(20), default="kg")
    unit_cost = Column(Float, default=0.0)
    last_reordered = Column(DateTime, default=datetime.utcnow)

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_type = Column(String(50), nullable=False)
    severity = Column(String(20), default=AlertSeverity.WARNING.value)
    message = Column(String(255), nullable=False)
    source_id = Column(String(50), nullable=True)
    is_resolved = Column(Boolean, default=False)
    recommended_action = Column(String(255), default="Inspect machine sensors and verify coolant level.")
    created_at = Column(DateTime, default=datetime.utcnow)

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    employee_code = Column(String(30), unique=True, index=True, nullable=False)
    department = Column(String(50), nullable=False)
    role_title = Column(String(50), nullable=False)
    assigned_machine_id = Column(Integer, ForeignKey("machines.id"), nullable=True)
    efficiency_rating = Column(Float, default=94.5)
    quality_score = Column(Float, default=98.2)
    created_at = Column(DateTime, default=datetime.utcnow)

    assigned_machine = relationship("Machine", back_populates="assigned_employees")
    shift_logs = relationship("EmployeeShiftLog", back_populates="employee")

class EmployeeShiftLog(Base):
    __tablename__ = "employee_shift_logs"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=True)
    shift_date = Column(String(20), nullable=False)
    clock_in_time = Column(DateTime, default=datetime.utcnow)
    clock_out_time = Column(DateTime, nullable=True)
    hours_worked = Column(Float, default=0.0)
    units_produced = Column(Integer, default=0)
    defective_units = Column(Integer, default=0)
    attendance_status = Column(String(30), default="present")

    employee = relationship("Employee", back_populates="shift_logs")
    machine = relationship("Machine")
