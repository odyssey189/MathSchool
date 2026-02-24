"""
학생 관리 시스템 데이터 모델
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Student:
    """학생 정보"""
    id: str  # 학생 ID (예: "S001")
    name: str  # 이름
    absence_dates: List[str] = field(default_factory=list)  # 2026년 1월 결석 날짜 (예: "2026-01-05")
    midterm_score: Optional[float] = None  # 중간고사 점수
    final_score: Optional[float] = None  # 기말고사 점수

    def to_dict(self) -> dict:
        """딕셔너리로 변환"""
        return {
            "id": self.id,
            "name": self.name,
            "absence_dates": self.absence_dates,
            "midterm_score": self.midterm_score,
            "final_score": self.final_score,
        }


@dataclass
class StudentResponse:
    """API 응답 형식"""
    success: bool
    message: str
    data: Optional[dict] = None
