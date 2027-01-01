from fastapi import APIRouter, UploadFile, HTTPException

from app.services.file_storage import save_file

router = APIRouter(
    prefix="/api/uploads",
    tags=["uploads"],
)


@router.post("/")
async def upload_files(files: list[UploadFile]):
    responses = []
    for file in files:
        try:
            filename, size = await save_file(file)

            responses.append({
                "filename": file.filename,
                "stored_as": filename,
                "size": size,
                "status": "uploaded",
            })

        except ValueError as error:
            raise HTTPException(
                status_code=400,
                detail=str(error),
            )

        finally:
            await file.close()
    return responses
