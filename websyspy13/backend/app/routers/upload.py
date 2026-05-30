"""
博士后进出站管理系统 - 文件上传路由
处理申请材料、考核材料等文件上传
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid
from datetime import datetime

router = APIRouter(prefix="/api/upload", tags=["文件上传"])

UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/", summary="上传文件")
async def upload_file(file: UploadFile = File(...)):
    """上传文件，返回文件路径"""
    if not file.filename:
        raise HTTPException(status_code=400, detail="文件名不能为空")

    allowed_extensions = {".pdf", ".doc", ".docx", ".jpg", ".jpeg", ".png", ".xlsx", ".xls", ".zip", ".rar"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed_extensions:
        raise HTTPException(status_code=400, detail=f"不支持的文件类型: {ext}")

    date_folder = datetime.now().strftime("%Y%m%d")
    upload_path = os.path.join(UPLOAD_DIR, date_folder)
    os.makedirs(upload_path, exist_ok=True)

    file_id = str(uuid.uuid4())[:8]
    new_filename = f"{file_id}_{file.filename}"
    file_path = os.path.join(upload_path, new_filename)

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    relative_path = f"{date_folder}/{new_filename}"

    return {
        "filename": file.filename,
        "path": relative_path,
        "url": f"/api/upload/files/{relative_path}",
        "size": len(content)
    }


@router.post("/batch", summary="批量上传文件")
async def upload_batch(files: list[UploadFile] = File(...)):
    """批量上传文件"""
    results = []
    for file in files:
        if not file.filename:
            continue

        date_folder = datetime.now().strftime("%Y%m%d")
        upload_path = os.path.join(UPLOAD_DIR, date_folder)
        os.makedirs(upload_path, exist_ok=True)

        file_id = str(uuid.uuid4())[:8]
        new_filename = f"{file_id}_{file.filename}"
        file_path = os.path.join(upload_path, new_filename)

        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)

        relative_path = f"{date_folder}/{new_filename}"
        results.append({
            "filename": file.filename,
            "path": relative_path,
            "url": f"/api/upload/files/{relative_path}",
            "size": len(content)
        })

    return results


from fastapi.responses import FileResponse


@router.get("/files/{date_folder}/{filename}", summary="下载文件")
def download_file(date_folder: str, filename: str):
    """下载文件"""
    file_path = os.path.join(UPLOAD_DIR, date_folder, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="文件不存在")
    return FileResponse(file_path, filename=filename)
