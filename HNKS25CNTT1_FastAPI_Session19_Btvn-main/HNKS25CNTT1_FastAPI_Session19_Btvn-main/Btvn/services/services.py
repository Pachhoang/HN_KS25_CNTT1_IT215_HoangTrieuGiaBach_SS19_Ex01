from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.Warehouse import Warehouse
from models.Packages import Packages
from models.Waybill import Waybill
from schemas.schemas import WarehouseCreate, PackageUpdate

def create_warehouse(db: Session, warehouse_data: WarehouseCreate):
    try:
        db_warehouse = Warehouse(**warehouse_data.model_dump())
        db.add(db_warehouse)
        db.commit()
        db.refresh(db_warehouse)
        return db_warehouse
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Lỗi thêm nhà kho."
        )

def get_warehouse_by_id(db: Session, warehouse_id: int):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy nhà kho yêu cầu."
        )
    return warehouse

def update_package(db: Session, package_id: int, package_data: PackageUpdate):
    db_package = db.query(Packages).filter(Packages.id == package_id).first()
    if not db_package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy kiện hàng."
        )
    
    update_data = package_data.model_dump(exclude_unset=True)
    
    try:
        for key, value in update_data.items():
            setattr(db_package, key, value)
        
        db.commit()
        db.refresh(db_package)
        return db_package
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Lỗi cập nhật kiện hàng."
        )

def delete_waybill(db: Session, waybill_id: int):
    db_waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not db_waybill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy vận đơn để xóa."
        )
    
    try:
        db.delete(db_waybill)
        db.commit()
        return {"message": "Xóa vận đơn vật lý thành công."}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Lỗi trong quá trình xóa."
        )