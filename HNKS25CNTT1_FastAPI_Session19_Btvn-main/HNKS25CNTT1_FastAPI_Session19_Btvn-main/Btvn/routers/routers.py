from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.schemas import WarehouseCreate, WarehouseDetailResponse, PackageUpdate, WaybillResponse
from services import services

router = APIRouter()

@router.post("/warehouses", response_model=WarehouseDetailResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse_endpoint(warehouse_data: WarehouseCreate, db: Session = Depends(get_db)):
    return services.create_warehouse(db, warehouse_data)

@router.get("/warehouses/{warehouse_id}", response_model=WarehouseDetailResponse)
def get_warehouse_endpoint(warehouse_id: int, db: Session = Depends(get_db)):
    return services.get_warehouse_by_id(db, warehouse_id)

@router.patch("/packages/{package_id}")
def update_package_endpoint(package_id: int, package_data: PackageUpdate, db: Session = Depends(get_db)):
    return services.update_package(db, package_id, package_data)

@router.delete("/waybills/{waybill_id}")
def delete_waybill_endpoint(waybill_id: int, db: Session = Depends(get_db)):
    return services.delete_waybill(db, waybill_id)