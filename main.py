"""
FastAPI 기반 학생 관리 REST API
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from service import StudentService

# FastAPI 앱 초기화
app = FastAPI(
    title="MathSchool 학생 관리 API",
    description="학원생 일자별 출석 및 결석 관리, 중간/기말고사 성적 관리",
    version="1.0.0",
)

# CORS 미들웨어 추가 (Streamlit 접근용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 서비스 인스턴스
service = StudentService()


# Pydantic 모델
class AddStudentRequest(BaseModel):
    """학생 추가 요청"""

    student_id: str
    name: str


class UpdateScoreRequest(BaseModel):
    """점수 업데이트 요청"""

    score: float


class StudentResponse(BaseModel):
    """학생 응답"""

    id: str
    name: str
    absence_dates: List[str]
    midterm_score: Optional[float] = None
    final_score: Optional[float] = None


class AbsenceResponse(BaseModel):
    """결석 정보 응답"""

    id: str
    name: str
    total_absences: int
    absence_dates: List[str]


class ScoreResponse(BaseModel):
    """점수 응답"""

    id: str
    name: str
    midterm_score: Optional[float] = None
    final_score: Optional[float] = None


class APIResponse(BaseModel):
    """API 응답"""

    success: bool
    message: str
    data: Optional[dict] = None


# 헬스 체크 엔드포인트
@app.get("/", tags=["Health"])
def root():
    """API 상태 확인"""
    return {"message": "MathSchool 학생 관리 API 서버 실행 중"}


# 1. 학생 추가 API
@app.post("/api/v1/students", tags=["Students"], response_model=APIResponse)
def add_student(request: AddStudentRequest):
    """
    새 학생을 추가합니다.
    
    - **student_id**: 학생 ID (예: S021)
    - **name**: 학생 이름
    """
    success, message = service.add_student(request.student_id, request.name)
    if not success:
        raise HTTPException(status_code=400, detail=message)
    return APIResponse(success=True, message=message)


# 2. 학생 삭제 API
@app.delete("/api/v1/students/{student_id}", tags=["Students"], response_model=APIResponse)
def delete_student(student_id: str):
    """
    학생을 삭제합니다.
    
    - **student_id**: 학생 ID (예: S001)
    """
    success, message = service.delete_student(student_id)
    if not success:
        raise HTTPException(status_code=404, detail=message)
    return APIResponse(success=True, message=message)


# 3. 학생별 결석 상황 조회 API
@app.get(
    "/api/v1/students/{student_id}/absence",
    tags=["Absence"],
    response_model=APIResponse,
)
def get_absence(student_id: str):
    """
    학생의 2026년 1월 결석 상황을 조회합니다.
    
    - **student_id**: 학생 ID (예: S001)
    """
    result = service.get_absence_for_student(student_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail=f"학생 ID {student_id}를 찾을 수 없습니다."
        )
    return APIResponse(
        success=True,
        message="결석 정보 조회 성공",
        data=result,
    )


# 4. 학생별 중간고사 점수 조회 API
@app.get(
    "/api/v1/students/{student_id}/midterm",
    tags=["Scores"],
    response_model=APIResponse,
)
def get_midterm_score(student_id: str):
    """
    학생의 중간고사 점수를 조회합니다.
    
    - **student_id**: 학생 ID (예: S001)
    """
    result = service.get_midterm_score(student_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail=f"학생 ID {student_id}를 찾을 수 없습니다."
        )
    return APIResponse(
        success=True,
        message="중간고사 점수 조회 성공",
        data=result,
    )


# 5. 학생별 기말고사 점수 조회 API
@app.get(
    "/api/v1/students/{student_id}/final",
    tags=["Scores"],
    response_model=APIResponse,
)
def get_final_score(student_id: str):
    """
    학생의 기말고사 점수를 조회합니다.
    
    - **student_id**: 학생 ID (예: S001)
    """
    result = service.get_final_score(student_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail=f"학생 ID {student_id}를 찾을 수 없습니다."
        )
    return APIResponse(
        success=True,
        message="기말고사 점수 조회 성공",
        data=result,
    )


# 추가 유틸리티 API
@app.get("/api/v1/students", tags=["Students"], response_model=APIResponse)
def get_all_students():
    """
    모든 학생 정보를 조회합니다.
    """
    students = service.get_all_students()
    return APIResponse(
        success=True,
        message="전체 학생 조회 성공",
        data={"students": students, "total": len(students)},
    )


@app.get("/api/v1/students/{student_id}", tags=["Students"], response_model=APIResponse)
def get_student_detail(student_id: str):
    """
    학생의 상세 정보를 조회합니다.
    
    - **student_id**: 학생 ID (예: S001)
    """
    result = service.get_student_by_id(student_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail=f"학생 ID {student_id}를 찾을 수 없습니다."
        )
    return APIResponse(
        success=True,
        message="학생 정보 조회 성공",
        data=result,
    )


@app.put(
    "/api/v1/students/{student_id}/midterm",
    tags=["Scores"],
    response_model=APIResponse,
)
def update_midterm_score(student_id: str, request: UpdateScoreRequest):
    """
    학생의 중간고사 점수를 업데이트합니다.
    
    - **student_id**: 학생 ID (예: S001)
    - **score**: 점수 (0~100)
    """
    success, message = service.update_midterm_score(student_id, request.score)
    if not success:
        raise HTTPException(status_code=400, detail=message)
    return APIResponse(success=True, message=message)


@app.put(
    "/api/v1/students/{student_id}/final",
    tags=["Scores"],
    response_model=APIResponse,
)
def update_final_score(student_id: str, request: UpdateScoreRequest):
    """
    학생의 기말고사 점수를 업데이트합니다.
    
    - **student_id**: 학생 ID (예: S001)
    - **score**: 점수 (0~100)
    """
    success, message = service.update_final_score(student_id, request.score)
    if not success:
        raise HTTPException(status_code=400, detail=message)
    return APIResponse(success=True, message=message)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
