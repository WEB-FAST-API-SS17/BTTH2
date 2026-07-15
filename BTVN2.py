from sqlalchemy import Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# ==========================================
# THỰC THỂ TRUNG GIAN (Association Table)
# ==========================================
# Đề yêu cầu dùng đối tượng Table cho bảng patient_medication
patient_medication = Table(
    'patient_medication',
    Base.metadata,
    Column('patient_id', Integer, ForeignKey('patients.id'), primary_key=True),
    Column('medication_id', Integer, ForeignKey('medications.id'), primary_key=True)
)

# ==========================================
# THỰC THỂ 1: DOCTOR (1 - N với Patient)
# ==========================================
class Doctor(Base):
    __tablename__ = 'doctors'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    specialty = Column(String(100), nullable=False)
    
    # Một bác sĩ quản lý nhiều bệnh nhân
    patients = relationship("Patient", back_populates="doctor")

# ==========================================
# THỰC THỂ 2: PATIENT (Trung tâm)
# ==========================================
class Patient(Base):
    __tablename__ = 'patients'
    
    id = Column(Integer, primary_key=True)
    patient_code = Column(String(20), unique=True, nullable=False)
    
    # Khóa ngoại 1-N trỏ về Doctor
    doctor_id = Column(Integer, ForeignKey('doctors.id'))
    
    # Đồng bộ 1-N với Doctor
    doctor = relationship("Doctor", back_populates="patients")
    
    # Quan hệ 1-1 với Insurance
    # QUAN TRỌNG: Phải có uselist=False theo đúng yêu cầu đề bài
    insurance = relationship("Insurance", back_populates="patient", uselist=False)
    
    # Quan hệ N-N với Medication qua bảng trung gian
    medications = relationship("Medication", secondary=patient_medication, back_populates="patients")

# ==========================================
# THỰC THỂ 3: INSURANCE (1 - 1 với Patient)
# ==========================================
class Insurance(Base):
    __tablename__ = 'insurances'
    
    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(50), nullable=False)
    expiry_date = Column(Date, nullable=False)
    
    # Khóa ngoại 1-1: Bắt buộc có unique=True để đảm bảo tính độc bản
    patient_id = Column(Integer, ForeignKey('patients.id'), unique=True, nullable=False)
    
    # Đồng bộ 1-1 ngược lại với Patient
    patient = relationship("Patient", back_populates="insurance")

# ==========================================
# THỰC THỂ 4: MEDICATION (N - N với Patient)
# ==========================================
class Medication(Base):
    __tablename__ = 'medications'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    
    # Đồng bộ N-N ngược lại qua bảng trung gian
    patients = relationship("Patient", secondary=patient_medication, back_populates="medications")