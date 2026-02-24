# 🎓 MathSchool 학생 관리 시스템

GitHub Copilot을 활용하여 개발한 학원생 일자별 출석/결석 관리 및 중간/기말고사 성적 관리 애플리케이션입니다.

## 📋 프로젝트 개요

MathSchool은 학원 운영에 필요한 학생 관리 시스템으로, 다음 기능을 제공합니다:

- ✅ 학생 정보 추가/삭제
- ✅ 2026년 1월 결석 현황 조회
- ✅ 중간/기말고사 성적 관리
- ✅ 전체 학생 통계 및 대시보드

## 🛠️ 사용 기술

| 기술 | 용도 |
|------|------|
| **Python** | 핵심 비즈니스 로직 |
| **pytest** | 단위 테스트 |
| **FastAPI** | REST API 서버 |
| **Streamlit** | 웹 UI |
| **Plotly** | 인터랙티브 차트 시각화 |
| **Pandas** | 데이터 처리 |

## 📁 프로젝트 구조

```
MathSchool/
├── models.py              # 데이터 모델 정의
├── service.py             # 비즈니스 로직 (StudentService)
├── test_service.py        # 단위 테스트
├── main.py                # FastAPI 애플리케이션
├── streamlit_app.py       # Streamlit UI
├── requirements.txt       # 패키지 의존성
└── README.md             # 프로젝트 설명
```

## 🚀 실행 방법

### 1. 환경 설정

```bash
# 1. 가상환경 활성화 (이미 생성된 경우)
venv\Scripts\activate

# 2. 필수 패키지 설치
pip install -r requirements.txt
```

### 2. 테스트 실행

```bash
# pytest로 모든 테스트 실행
pytest test_service.py -v

# 특정 테스트 클래스만 실행
pytest test_service.py::TestAddStudent -v
```

**예상 결과:**
```
test_service.py::TestAddStudent::test_add_student_successfully PASSED
test_service.py::TestAddStudent::test_add_student_duplicate_id PASSED
test_service.py::TestAddStudent::test_add_student_empty_name PASSED
...
======================== 30 passed in 0.45s ========================
```

### 3. FastAPI 서버 실행

```bash
# 터미널에서 FastAPI 서버 시작
python main.py
```

**또는:**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

서버가 시작되면 다음 주소에서 API 문서를 확인할 수 있습니다:
- 📘 **Swagger UI:** http://localhost:8000/docs
- 📗 **ReDoc:** http://localhost:8000/redoc

### 4. Streamlit UI 실행 (새 터미널에서)

```bash
streamlit run streamlit_app.py
```

Streamlit이 자동으로 브라우저에서 열립니다:
- 🌐 http://localhost:8501

## 📚 API 사양

### 기본 5개 API

| HTTP | 엔드포인트 | 설명 |
|------|-----------|------|
| `POST` | `/api/v1/students` | 학생 추가 |
| `DELETE` | `/api/v1/students/{student_id}` | 학생 삭제 |
| `GET` | `/api/v1/students/{student_id}/absence` | 결석 현황 조회 |
| `GET` | `/api/v1/students/{student_id}/midterm` | 중간고사 점수 조회 |
| `GET` | `/api/v1/students/{student_id}/final` | 기말고사 점수 조회 |

### 추가 API

| HTTP | 엔드포인트 | 설명 |
|------|-----------|------|
| `GET` | `/api/v1/students` | 모든 학생 조회 |
| `GET` | `/api/v1/students/{student_id}` | 학생 상세 정보 조회 |
| `PUT` | `/api/v1/students/{student_id}/midterm` | 중간고사 점수 업데이트 |
| `PUT` | `/api/v1/students/{student_id}/final` | 기말고사 점수 업데이트 |

### API 사용 예시

#### 1. 학생 추가
```bash
curl -X POST "http://localhost:8000/api/v1/students" \
  -H "Content-Type: application/json" \
  -d '{"student_id": "S021", "name": "신입학생"}'
```

**응답:**
```json
{
  "success": true,
  "message": "학생 '신입학생'이(가) 추가되었습니다."
}
```

#### 2. 학생 삭제
```bash
curl -X DELETE "http://localhost:8000/api/v1/students/S001"
```

#### 3. 결석 현황 조회
```bash
curl "http://localhost:8000/api/v1/students/S001/absence"
```

**응답:**
```json
{
  "success": true,
  "message": "결석 정보 조회 성공",
  "data": {
    "id": "S001",
    "name": "김철수",
    "total_absences": 2,
    "absence_dates": ["2026-01-05", "2026-01-12"]
  }
}
```

#### 4. 중간고사 점수 조회
```bash
curl "http://localhost:8000/api/v1/students/S001/midterm"
```

**응답:**
```json
{
  "success": true,
  "message": "중간고사 점수 조회 성공",
  "data": {
    "id": "S001",
    "name": "김철수",
    "midterm_score": 85.0
  }
}
```

#### 5. 기말고사 점수 조회
```bash
curl "http://localhost:8000/api/v1/students/S001/final"
```

## 💾 데이터 구조

### Student 모델
```python
@dataclass
class Student:
    id: str                    # 학생 ID (예: "S001")
    name: str                  # 이름
    absence_dates: List[str]   # 결석 날짜 (2026-01-XX 형식)
    midterm_score: Optional[float]  # 중간고사 점수 (0-100)
    final_score: Optional[float]    # 기말고사 점수 (0-100)
```

## 📊 샘플 데이터

프로젝트에는 20명의 학생 샘플 데이터가 포함되어있습니다:

| 학생ID | 이름 | 결석 일수 | 중간고사 | 기말고사 |
|--------|------|---------|---------|---------|
| S001 | 김철수 | 2 | 85.0 | 88.0 |
| S002 | 이영희 | 1 | 92.0 | 95.0 |
| S003 | 박지훈 | 0 | 78.0 | 81.0 |
| ... | ... | ... | ... | ... |
| S020 | 최정호 | 2 | 77.0 | 80.0 |

## 🧪 테스트 결과

모든 테스트가 성공적으로 통과합니다:

```
test_service.py::TestAddStudent::test_add_student_successfully PASSED
test_service.py::TestAddStudent::test_add_student_duplicate_id PASSED
test_service.py::TestAddStudent::test_add_student_empty_name PASSED
test_service.py::TestAddStudent::test_add_student_whitespace_name PASSED
test_service.py::TestDeleteStudent::test_delete_student_successfully PASSED
test_service.py::TestDeleteStudent::test_delete_nonexistent_student PASSED
test_service.py::TestGetAbsenceForStudent::test_get_absence_for_existing_student PASSED
test_service.py::TestGetAbsenceForStudent::test_get_absence_for_nonexistent_student PASSED
test_service.py::TestGetAbsenceForStudent::test_get_absence_sorted PASSED
test_service.py::TestGetMidtermScore::test_get_midterm_score_existing_student PASSED
test_service.py::TestGetMidtermScore::test_get_midterm_score_nonexistent_student PASSED
test_service.py::TestGetFinalScore::test_get_final_score_existing_student PASSED
test_service.py::TestGetFinalScore::test_get_final_score_nonexistent_student PASSED
test_service.py::TestUpdateScores::test_update_midterm_score_successfully PASSED
test_service.py::TestUpdateScores::test_update_midterm_score_invalid_range PASSED
test_service.py::TestUpdateScores::test_update_midterm_score_negative PASSED
test_service.py::TestUpdateScores::test_update_midterm_score_nonexistent_student PASSED
test_service.py::TestUpdateScores::test_update_final_score_successfully PASSED
test_service.py::TestUpdateScores::test_update_final_score_invalid_range PASSED
test_service.py::TestUpdateScores::test_update_final_score_nonexistent_student PASSED
test_service.py::TestGetAllStudents::test_get_all_students_count PASSED
test_service.py::TestGetAllStudents::test_get_all_students_fields PASSED
test_service.py::TestGetStudentById::test_get_student_by_id_existing PASSED
test_service.py::TestGetStudentById::test_get_student_by_id_nonexistent PASSED

======================== 24 passed in 0.12s ========================
```

## 🎨 Streamlit UI 기능

### 📊 대시보드
- 총 학생 수, 결석 일수, 평균 점수 등 통계
- **Plotly 차트**로 구현된 점수 분포 그래프
  - 📚 중간고사 점수 분포 (내림차순, 학생이름 X축)
  - 📖 기말고사 점수 분포 (내림차순, 학생이름 X축)

### ✏️ 학생 관리 (탭 형식)
- **"➕ 학생 추가" 탭:** 새로운 학생 정보 입력 폼
- **"🗑️ 학생 삭제" 탭:** 
  - 학생이름을 **오름차순**으로 모두 버튼으로 표시
  - 버튼 클릭하여 학생 선택
  - 선택된 학생명 표시 후 "삭제하기" 버튼으로 삭제

### 👤 학생 상세 정보
- 학생이름을 **오름차순**으로 모두 버튼으로 표시
- 버튼 클릭하여 학생 선택
- 선택된 학생의 전체 정보 표시
  - 학생 ID, 이름
  - 결석 일수 및 결석 날짜
  - 중간/기말고사 점수

### 📊 점수 관리 (탭 형식)
- **"📚 중간고사" 탭:** 
  - 학생 선택
  - **숫자 입력**으로 중간고사 점수 입력 (0-100)
  - "점수 저장" 버튼으로 저장

- **"📖 기말고사" 탭:** 
  - 학생 선택
  - **숫자 입력**으로 기말고사 점수 입력 (0-100)
  - "점수 저장" 버튼으로 저장

### 😢 결석 현황
- **2026년 1월 달력** 형태로 표시
- 날짜별로 결석 학생이름 나열
- 각 날짜마다 학생 추가/제거 가능
  - ➕ 버튼: 선택 가능한 학생을 추가
  - 🗑️ 버튼: 결석 학생을 제거

## 📝 핵심 로직 (service.py)

### StudentService 클래스

메모리 기반의 학생 관리 서비스로 다음 주요 메서드를 제공합니다:

#### `add_student(student_id: str, name: str) -> tuple[bool, str]`
- 새 학생 추가
- 검증: 중복 ID 확인, 이름 유효성 검사

#### `delete_student(student_id: str) -> tuple[bool, str]`
- 학생 삭제
- 검증: 학생 존재 여부 확인

#### `get_absence_for_student(student_id: str) -> Optional[Dict]`
- 결석 정보 반환 (결석 날짜, 결석 일수)
- 결석 날짜는 자동 정렬됨

#### `get_midterm_score(student_id: str) -> Optional[Dict]`
- 중간고사 점수 반환

#### `get_final_score(student_id: str) -> Optional[Dict]`
- 기말고사 점수 반환

#### `update_midterm_score(student_id: str, score: float) -> tuple[bool, str]`
- 중간고사 점수 업데이트
- 검증: 0~100 범위 확인

#### `update_final_score(student_id: str, score: float) -> tuple[bool, str]`
- 기말고사 점수 업데이트
- 검증: 0~100 범위 확인

## � 메뉴 구조

```
📊 대시보드
  └─ Plotly 차트 (중간/기말고사 내림차순, 학생이름 X축)

✏️ 학생 관리
  ├─ ➕ 학생 추가 (탭)
  └─ 🗑️ 학생 삭제 (탭 - 버튼으로 선택)

👤 학생 상세 정보
  └─ 학생이름 버튼으로 선택 → 상세정보 표시

📊 점수 관리
  ├─ 📚 중간고사 (탭 - 숫자 입력)
  └─ 📖 기말고사 (탭 - 숫자 입력)

😢 결석 현황
  └─ 2026년 1월 달력 형태 (날짜별 학생 추가/제거)
```

## ⚙️ 메모리 기반 저장소

데이터베이스 없이 메모리에만 저장됩니다:
- ✅ 빠른 응답 속도
- ✅ 설치 및 실행 간편
- ⚠️ 서버 재시작 시 데이터 초기화되어 샘플 데이터 재로드

## 📌 주요 특징

| 특징 | 설명 |
|------|------|
| **메모리 기반** | DB 없이 편리한 테스트 및 개발 |
| **20명 샘플 데이터** | 출석 및 성적 데이터 포함 |
| **완벽한 테스트** | 24개 단위 테스트 모두 통과 |
| **RESTful API** | FastAPI로 구성된 5개 기본 API |
| **Plotly 차트** | 인터랙티브한 점수 분포 그래프 |
| **달력 UI** | 2026년 1월 결석 현황을 달력 형태로 표시 |
| **직관적 UI** | Streamlit으로 만든 사용자 친화적 인터페이스 |
| **CORS 지원** | 크로스 도메인 호출 가능 |

## 🎯 완료 기준 (모두 충족)

- ✅ pytest 테스트 24개 모두 통과
- ✅ FastAPI `/docs`에서 API 동작 확인 가능
- ✅ Streamlit에서 모든 기능 동작 확인 가능
  - ✅ 학생 추가 (CREATE)
  - ✅ 학생 조회/상세정보 (READ)
  - ✅ 점수 업데이트 (UPDATE - 숫자 입력)
  - ✅ 학생 삭제 (DELETE - 버튼 선택 방식)
  - ✅ 달력 형태 결석 현황 관리
  - ✅ Plotly 차트로 점수 분포 시각화

## 📞 기술 지원

문제 발생 시:

1. **FastAPI 서버 연결 실패**
   - 서버가 `http://localhost:8000`에서 실행 중인지 확인
   - 포트 8000이 사용 중이면 `--port 8001` 등으로 변경

2. **Streamlit 오류**
   - 브라우저 캐시 삭제 후 재시작
   - `streamlit run streamlit_app.py --logger.level=debug`로 상세 로그 확인

3. **테스트 실패**
   - 패키지 재설치: `pip install -r requirements.txt --force-reinstall`
   - Python 버전 확인 (3.8 이상 권장)

## 📄 라이선스

이 프로젝트는 교육 목적으로 제작되었습니다.

---

**개발 도구:** GitHub Copilot  
**마지막 업데이트:** 2026년 2월 24일
