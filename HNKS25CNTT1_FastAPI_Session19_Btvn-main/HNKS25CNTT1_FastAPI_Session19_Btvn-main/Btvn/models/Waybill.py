from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(100), nullable=False, unique=True)
    shipping_status = Column(String(100), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True, nullable=False)
    
    package = relationship("Packages", back_populates="waybill")