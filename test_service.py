"""
StudentService 단위 테스트
"""
import pytest
from service import StudentService


@pytest.fixture
def service():
    """테스트용 서비스 인스턴스"""
    return StudentService()


class TestAddStudent:
    """학생 추가 테스트"""

    def test_add_student_successfully(self, service):
        """새 학생을 성공적으로 추가"""
        success, message = service.add_student("S021", "테스트학생")
        assert success is True
        assert "추가되었습니다" in message
        assert "S021" in service.students

    def test_add_student_duplicate_id(self, service):
        """기존 학생 ID로 추가 시도"""
        success, message = service.add_student("S001", "중복학생")
        assert success is False
        assert "이미 존재합니다" in message

    def test_add_student_empty_name(self, service):
        """빈 이름으로 학생 추가 시도"""
        success, message = service.add_student("S021", "")
        assert success is False
        assert "비어있을 수 없습니다" in message

    def test_add_student_whitespace_name(self, service):
        """공백만 있는 이름으로 학생 추가 시도"""
        success, message = service.add_student("S021", "   ")
        assert success is False
        assert "비어있을 수 없습니다" in message


class TestDeleteStudent:
    """학생 삭제 테스트"""

    def test_delete_student_successfully(self, service):
        """기존 학생을 성공적으로 삭제"""
        success, message = service.delete_student("S001")
        assert success is True
        assert "삭제되었습니다" in message
        assert "S001" not in service.students

    def test_delete_nonexistent_student(self, service):
        """존재하지 않는 학생 삭제 시도"""
        success, message = service.delete_student("S999")
        assert success is False
        assert "찾을 수 없습니다" in message


class TestGetAbsenceForStudent:
    """결석 상황 조회 테스트"""

    def test_get_absence_for_existing_student(self, service):
        """기존 학생의 결석 정보 조회"""
        result = service.get_absence_for_student("S001")
        assert result is not None
        assert result["id"] == "S001"
        assert result["name"] == "김철수"
        assert "absence_dates" in result
        assert "total_absences" in result
        assert 2 == result["total_absences"]

    def test_get_absence_for_nonexistent_student(self, service):
        """존재하지 않는 학생의 결석 정보 조회"""
        result = service.get_absence_for_student("S999")
        assert result is None

    def test_get_absence_sorted(self, service):
        """결석 날짜가 정렬되어 있는지 확인"""
        result = service.get_absence_for_student("S001")
        assert result["absence_dates"] == sorted(result["absence_dates"])


class TestGetMidtermScore:
    """중간고사 점수 조회 테스트"""

    def test_get_midterm_score_existing_student(self, service):
        """기존 학생의 중간고사 점수 조회"""
        result = service.get_midterm_score("S001")
        assert result is not None
        assert result["id"] == "S001"
        assert result["name"] == "김철수"
        assert result["midterm_score"] == 85.0

    def test_get_midterm_score_nonexistent_student(self, service):
        """존재하지 않는 학생의 중간고사 점수 조회"""
        result = service.get_midterm_score("S999")
        assert result is None


class TestGetFinalScore:
    """기말고사 점수 조회 테스트"""

    def test_get_final_score_existing_student(self, service):
        """기존 학생의 기말고사 점수 조회"""
        result = service.get_final_score("S001")
        assert result is not None
        assert result["id"] == "S001"
        assert result["name"] == "김철수"
        assert result["final_score"] == 88.0

    def test_get_final_score_nonexistent_student(self, service):
        """존재하지 않는 학생의 기말고사 점수 조회"""
        result = service.get_final_score("S999")
        assert result is None


class TestUpdateScores:
    """점수 업데이트 테스트"""

    def test_update_midterm_score_successfully(self, service):
        """중간고사 점수 성공적으로 업데이트"""
        success, message = service.update_midterm_score("S001", 90.0)
        assert success is True
        assert "업데이트되었습니다" in message
        assert service.students["S001"].midterm_score == 90.0

    def test_update_midterm_score_invalid_range(self, service):
        """중간고사 점수 범위 초과로 업데이트 시도"""
        success, message = service.update_midterm_score("S001", 150.0)
        assert success is False
        assert "0~100 사이" in message

    def test_update_midterm_score_negative(self, service):
        """음수 중간고사 점수로 업데이트 시도"""
        success, message = service.update_midterm_score("S001", -10.0)
        assert success is False
        assert "0~100 사이" in message

    def test_update_midterm_score_nonexistent_student(self, service):
        """존재하지 않는 학생의 중간고사 점수 업데이트 시도"""
        success, message = service.update_midterm_score("S999", 90.0)
        assert success is False
        assert "찾을 수 없습니다" in message

    def test_update_final_score_successfully(self, service):
        """기말고사 점수 성공적으로 업데이트"""
        success, message = service.update_final_score("S001", 95.0)
        assert success is True
        assert "업데이트되었습니다" in message
        assert service.students["S001"].final_score == 95.0

    def test_update_final_score_invalid_range(self, service):
        """기말고사 점수 범위 초과로 업데이트 시도"""
        success, message = service.update_final_score("S001", 101.0)
        assert success is False
        assert "0~100 사이" in message

    def test_update_final_score_nonexistent_student(self, service):
        """존재하지 않는 학생의 기말고사 점수 업데이트 시도"""
        success, message = service.update_final_score("S999", 90.0)
        assert success is False
        assert "찾을 수 없습니다" in message


class TestGetAllStudents:
    """모든 학생 조회 테스트"""

    def test_get_all_students_count(self, service):
        """모든 학생 조회 시 20명인지 확인"""
        students = service.get_all_students()
        assert len(students) == 20

    def test_get_all_students_fields(self, service):
        """모든 학생의 필드가 올바른지 확인"""
        students = service.get_all_students()
        for student in students:
            assert "id" in student
            assert "name" in student
            assert "absence_dates" in student
            assert "midterm_score" in student
            assert "final_score" in student


class TestGetStudentById:
    """학생 ID로 학생 정보 조회 테스트"""

    def test_get_student_by_id_existing(self, service):
        """기존 학생 정보 조회"""
        student = service.get_student_by_id("S001")
        assert student is not None
        assert student["id"] == "S001"
        assert student["name"] == "김철수"

    def test_get_student_by_id_nonexistent(self, service):
        """존재하지 않는 학생 정보 조회"""
        student = service.get_student_by_id("S999")
        assert student is None
