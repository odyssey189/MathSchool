"""
학생 관리 핵심 로직 (비즈니스 로직)
"""
from typing import List, Optional, Dict
from models import Student


class StudentService:
    """학생 관리 서비스"""

    def __init__(self):
        """메모리 기반 학생 저장소 초기화"""
        self.students: Dict[str, Student] = {}
        self._load_sample_data()

    def _load_sample_data(self):
        """20명의 샘플 학생 데이터 로드"""
        sample_students = [
            Student(
                id="S001",
                name="김철수",
                absence_dates=["2026-01-05", "2026-01-12"],
                midterm_score=85.0,
                final_score=88.0,
            ),
            Student(
                id="S002",
                name="이영희",
                absence_dates=["2026-01-15"],
                midterm_score=92.0,
                final_score=95.0,
            ),
            Student(
                id="S003",
                name="박지훈",
                absence_dates=[],
                midterm_score=78.0,
                final_score=81.0,
            ),
            Student(
                id="S004",
                name="최민지",
                absence_dates=["2026-01-08", "2026-01-22"],
                midterm_score=88.0,
                final_score=90.0,
            ),
            Student(
                id="S005",
                name="정수현",
                absence_dates=["2026-01-20"],
                midterm_score=75.0,
                final_score=79.0,
            ),
            Student(
                id="S006",
                name="강민준",
                absence_dates=[],
                midterm_score=95.0,
                final_score=98.0,
            ),
            Student(
                id="S007",
                name="배수진",
                absence_dates=["2026-01-10"],
                midterm_score=82.0,
                final_score=85.0,
            ),
            Student(
                id="S008",
                name="임하연",
                absence_dates=["2026-01-02", "2026-01-16"],
                midterm_score=86.0,
                final_score=89.0,
            ),
            Student(
                id="S009",
                name="윤준호",
                absence_dates=[],
                midterm_score=91.0,
                final_score=93.0,
            ),
            Student(
                id="S010",
                name="서지은",
                absence_dates=["2026-01-07"],
                midterm_score=80.0,
                final_score=83.0,
            ),
            Student(
                id="S011",
                name="홍준기",
                absence_dates=["2026-01-14", "2026-01-28"],
                midterm_score=73.0,
                final_score=76.0,
            ),
            Student(
                id="S012",
                name="손지현",
                absence_dates=[],
                midterm_score=87.0,
                final_score=91.0,
            ),
            Student(
                id="S013",
                name="유민석",
                absence_dates=["2026-01-21"],
                midterm_score=79.0,
                final_score=82.0,
            ),
            Student(
                id="S014",
                name="곽소연",
                absence_dates=["2026-01-09", "2026-01-23"],
                midterm_score=84.0,
                final_score=87.0,
            ),
            Student(
                id="S015",
                name="문태훈",
                absence_dates=[],
                midterm_score=90.0,
                final_score=92.0,
            ),
            Student(
                id="S016",
                name="조하윤",
                absence_dates=["2026-01-06"],
                midterm_score=72.0,
                final_score=75.0,
            ),
            Student(
                id="S017",
                name="김다인",
                absence_dates=["2026-01-19", "2026-01-26"],
                midterm_score=88.0,
                final_score=90.0,
            ),
            Student(
                id="S018",
                name="박준모",
                absence_dates=[],
                midterm_score=93.0,
                final_score=96.0,
            ),
            Student(
                id="S019",
                name="이채영",
                absence_dates=["2026-01-13"],
                midterm_score=81.0,
                final_score=84.0,
            ),
            Student(
                id="S020",
                name="최정호",
                absence_dates=["2026-01-03", "2026-01-17"],
                midterm_score=77.0,
                final_score=80.0,
            ),
        ]

        for student in sample_students:
            self.students[student.id] = student

    def add_student(self, student_id: str, name: str) -> tuple[bool, str]:
        """
        새 학생 추가
        
        Args:
            student_id: 학생 ID
            name: 학생 이름
            
        Returns:
            (성공 여부, 메시지)
        """
        if student_id in self.students:
            return False, f"학생 ID {student_id}는 이미 존재합니다."

        if not name or not name.strip():
            return False, "학생 이름은 비어있을 수 없습니다."

        self.students[student_id] = Student(
            id=student_id, name=name, absence_dates=[], midterm_score=None, final_score=None
        )
        return True, f"학생 '{name}'이(가) 추가되었습니다."

    def delete_student(self, student_id: str) -> tuple[bool, str]:
        """
        학생 삭제
        
        Args:
            student_id: 학생 ID
            
        Returns:
            (성공 여부, 메시지)
        """
        if student_id not in self.students:
            return False, f"학생 ID {student_id}를 찾을 수 없습니다."

        student_name = self.students[student_id].name
        del self.students[student_id]
        return True, f"학생 '{student_name}'이(가) 삭제되었습니다."

    def get_absence_for_student(self, student_id: str) -> Optional[Dict]:
        """
        학생별 2026년 1월 결석 상황 조회
        
        Args:
            student_id: 학생 ID
            
        Returns:
            학생 정보 및 결석 날짜, 또는 None
        """
        if student_id not in self.students:
            return None

        student = self.students[student_id]
        return {
            "id": student.id,
            "name": student.name,
            "total_absences": len(student.absence_dates),
            "absence_dates": sorted(student.absence_dates),
        }

    def get_midterm_score(self, student_id: str) -> Optional[Dict]:
        """
        학생별 중간고사 점수 조회
        
        Args:
            student_id: 학생 ID
            
        Returns:
            학생 정보 및 중간고사 점수, 또는 None
        """
        if student_id not in self.students:
            return None

        student = self.students[student_id]
        return {
            "id": student.id,
            "name": student.name,
            "midterm_score": student.midterm_score,
        }

    def get_final_score(self, student_id: str) -> Optional[Dict]:
        """
        학생별 기말고사 점수 조회
        
        Args:
            student_id: 학생 ID
            
        Returns:
            학생 정보 및 기말고사 점수, 또는 None
        """
        if student_id not in self.students:
            return None

        student = self.students[student_id]
        return {
            "id": student.id,
            "name": student.name,
            "final_score": student.final_score,
        }

    def get_all_students(self) -> List[Dict]:
        """
        모든 학생 정보 조회
        
        Returns:
            학생 목록
        """
        return [student.to_dict() for student in self.students.values()]

    def get_student_by_id(self, student_id: str) -> Optional[Dict]:
        """
        학생 ID로 학생 정보 조회
        
        Args:
            student_id: 학생 ID
            
        Returns:
            학생 정보, 또는 None
        """
        if student_id not in self.students:
            return None
        return self.students[student_id].to_dict()

    def update_midterm_score(self, student_id: str, score: float) -> tuple[bool, str]:
        """
        학생의 중간고사 점수 업데이트
        
        Args:
            student_id: 학생 ID
            score: 점수
            
        Returns:
            (성공 여부, 메시지)
        """
        if student_id not in self.students:
            return False, f"학생 ID {student_id}를 찾을 수 없습니다."

        if not (0 <= score <= 100):
            return False, "점수는 0~100 사이여야 합니다."

        self.students[student_id].midterm_score = score
        return True, f"학생 {self.students[student_id].name}의 중간고사 점수가 {score}로 업데이트되었습니다."

    def update_final_score(self, student_id: str, score: float) -> tuple[bool, str]:
        """
        학생의 기말고사 점수 업데이트
        
        Args:
            student_id: 학생 ID
            score: 점수
            
        Returns:
            (성공 여부, 메시지)
        """
        if student_id not in self.students:
            return False, f"학생 ID {student_id}를 찾을 수 없습니다."

        if not (0 <= score <= 100):
            return False, "점수는 0~100 사이여야 합니다."

        self.students[student_id].final_score = score
        return True, f"학생 {self.students[student_id].name}의 기말고사 점수가 {score}로 업데이트되었습니다."
