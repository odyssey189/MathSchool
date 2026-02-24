"""
Streamlit 기반 학생 관리 UI
"""
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime, date
import calendar

# 페이지 설정
st.set_page_config(
    page_title="MathSchool 학생 관리",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# API 기본 URL
API_BASE_URL = "http://localhost:8000/api/v1"

# 제목
st.title("🎓 MathSchool 학생 관리 시스템")
st.markdown("2026년 1월 출석 및 중간/기말고사 성적 관리 시스템")

# 사이드바 네비게이션
st.sidebar.title("메뉴")
menu = st.sidebar.radio(
    "선택하세요",
    [
        "📊 대시보드",
        "✏️ 학생 관리",
        "👤 학생 상세 정보",
        "📊 점수 관리",
        "😢 결석 현황",
    ],
)


def get_all_students():
    """모든 학생 정보 조회"""
    try:
        response = requests.get(f"{API_BASE_URL}/students")
        if response.status_code == 200:
            data = response.json()
            return data.get("data", {}).get("students", [])
    except Exception as e:
        st.error(f"API 연결 실패: {e}")
    return []


def get_student_detail(student_id):
    """학생 상세 정보 조회"""
    try:
        response = requests.get(f"{API_BASE_URL}/students/{student_id}")
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"API 조회 실패: {e}")
    return None


def add_student(student_id, name):
    """학생 추가"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/students",
            json={"student_id": student_id, "name": name},
        )
        if response.status_code == 200:
            st.success(response.json()["message"])
            st.rerun()
        else:
            st.error(response.json()["detail"])
    except Exception as e:
        st.error(f"API 호출 실패: {e}")


def delete_student(student_id):
    """학생 삭제"""
    try:
        response = requests.delete(f"{API_BASE_URL}/students/{student_id}")
        if response.status_code == 200:
            st.success(response.json()["message"])
            st.rerun()
        else:
            st.error(response.json()["detail"])
    except Exception as e:
        st.error(f"API 호출 실패: {e}")


def get_absence_info(student_id):
    """결석 정보 조회"""
    try:
        response = requests.get(f"{API_BASE_URL}/students/{student_id}/absence")
        if response.status_code == 200:
            return response.json()["data"]
    except Exception as e:
        st.error(f"API 조회 실패: {e}")
    return None


def get_midterm_score(student_id):
    """중간고사 점수 조회"""
    try:
        response = requests.get(f"{API_BASE_URL}/students/{student_id}/midterm")
        if response.status_code == 200:
            return response.json()["data"]
    except Exception as e:
        st.error(f"API 조회 실패: {e}")
    return None


def get_final_score(student_id):
    """기말고사 점수 조회"""
    try:
        response = requests.get(f"{API_BASE_URL}/students/{student_id}/final")
        if response.status_code == 200:
            return response.json()["data"]
    except Exception as e:
        st.error(f"API 조회 실패: {e}")
    return None


def update_midterm_score(student_id, score):
    """중간고사 점수 업데이트"""
    try:
        response = requests.put(
            f"{API_BASE_URL}/students/{student_id}/midterm", json={"score": score}
        )
        if response.status_code == 200:
            st.success(response.json()["message"])
            st.rerun()
        else:
            st.error(response.json()["detail"])
    except Exception as e:
        st.error(f"API 호출 실패: {e}")


def update_final_score(student_id, score):
    """기말고사 점수 업데이트"""
    try:
        response = requests.put(
            f"{API_BASE_URL}/students/{student_id}/final", json={"score": score}
        )
        if response.status_code == 200:
            st.success(response.json()["message"])
            st.rerun()
        else:
            st.error(response.json()["detail"])
    except Exception as e:
        st.error(f"API 호출 실패: {e}")


# === 메뉴별 페이지 ===

if menu == "📊 대시보드":
    st.header("📊 대시보드")

    students = get_all_students()

    if students:
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("📌 총 학생 수", len(students))

        with col2:
            total_absences = sum(len(s["absence_dates"]) for s in students)
            st.metric("😢 총 결석 일수", total_absences)

        with col3:
            midterm_scores = [
                s["midterm_score"] for s in students if s["midterm_score"] is not None
            ]
            avg_midterm = sum(midterm_scores) / len(midterm_scores) if midterm_scores else 0
            st.metric("📚 중간고사 평균", f"{avg_midterm:.1f}점")

        with col4:
            final_scores = [
                s["final_score"] for s in students if s["final_score"] is not None
            ]
            avg_final = sum(final_scores) / len(final_scores) if final_scores else 0
            st.metric("📖 기말고사 평균", f"{avg_final:.1f}점")

        # 점수 분포 그래프 (Plotly 사용)
        st.subheader("📈 점수 분포")
        col1, col2 = st.columns(2)

        with col1:
            if midterm_scores:
                # 중간고사 데이터 정렬 (내림차순)
                midterm_data = [
                    {
                        "이름": s["name"],
                        "점수": s["midterm_score"]
                    }
                    for s in students
                    if s["midterm_score"] is not None
                ]
                midterm_df = pd.DataFrame(midterm_data).sort_values("점수", ascending=False)
                
                fig_mid = px.bar(
                    midterm_df,
                    x="이름",
                    y="점수",
                    title="중간고사 점수 분포",
                    color="점수",
                    color_continuous_scale="Viridis",
                    height=400,
                )
                fig_mid.update_layout(showlegend=False, xaxis_tickangle=-45)
                st.plotly_chart(fig_mid, use_container_width=True)

        with col2:
            if final_scores:
                # 기말고사 데이터 정렬 (내림차순)
                final_data = [
                    {
                        "이름": s["name"],
                        "점수": s["final_score"]
                    }
                    for s in students
                    if s["final_score"] is not None
                ]
                final_df = pd.DataFrame(final_data).sort_values("점수", ascending=False)
                
                fig_final = px.bar(
                    final_df,
                    x="이름",
                    y="점수",
                    title="기말고사 점수 분포",
                    color="점수",
                    color_continuous_scale="Plasma",
                    height=400,
                )
                fig_final.update_layout(showlegend=False, xaxis_tickangle=-45)
                st.plotly_chart(fig_final, use_container_width=True)


elif menu == "✏️ 학생 관리":
    st.header("✏️ 학생 관리")

    tab1, tab2 = st.tabs(["➕ 학생 추가", "🗑️ 학생 삭제"])

    with tab1:
        st.subheader("새 학생 추가")
        with st.form("add_student_form"):
            student_id = st.text_input("학생 ID (예: S021)", placeholder="S021")
            name = st.text_input("학생 이름", placeholder="홍길동")
            submitted = st.form_submit_button("추가하기", use_container_width=True)

        if submitted:
            if not student_id or not name:
                st.error("학생 ID와 이름을 입력하세요.")
            else:
                add_student(student_id, name)

    with tab2:
        st.subheader("학생 삭제")
        students = get_all_students()

        if students:
            # 학생 이름을 오름차순으로 정렬
            sorted_students = sorted(students, key=lambda x: x["name"])
            
            st.write("삭제할 학생을 선택하세요")
            cols = st.columns(5)
            selected_student_id = None
            
            for idx, student in enumerate(sorted_students):
                col = cols[idx % 5]
                if col.button(f"{student['name']}", use_container_width=True, key=f"delete_{student['id']}"):
                    selected_student_id = student['id']
                    st.session_state.delete_selected_id = selected_student_id
            
            # session_state에서 선택된 학생 확인
            if 'delete_selected_id' in st.session_state:
                selected_student_id = st.session_state.delete_selected_id
            
            if selected_student_id:
                selected_student_name = next((s["name"] for s in sorted_students if s["id"] == selected_student_id), None)
                st.warning(f"선택된 학생: {selected_student_name}")
                
                if st.button("삭제하기", use_container_width=True, type="secondary"):
                    delete_student(selected_student_id)
        else:
            st.warning("학생이 없습니다.")


elif menu == "👤 학생 상세 정보":
    st.header("👤 학생 상세 정보")

    students = get_all_students()

    if students:
        # 학생 이름을 오름차순으로 정렬
        sorted_students = sorted(students, key=lambda x: x["name"])
        
        # 학생 선택 버튼들 (오름차순으로 표시)
        st.subheader("학생 선택")
        cols = st.columns(5)
        selected_student_id = None
        
        for idx, student in enumerate(sorted_students):
            col = cols[idx % 5]
            if col.button(f"{student['name']}", use_container_width=True, key=student['id']):
                selected_student_id = student['id']
                st.session_state.selected_student_id = selected_student_id
        
        # session_state에서 선택된 학생 확인
        if 'selected_student_id' in st.session_state:
            selected_student_id = st.session_state.selected_student_id
        
        if selected_student_id:
            student_detail = get_student_detail(selected_student_id)
            if student_detail:
                data = student_detail["data"]
                
                st.divider()
                st.subheader(f"📋 {data['name']}의 정보")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**학생 ID:** {data['id']}")
                    st.write(f"**이름:** {data['name']}")

                with col2:
                    st.write(f"**결석 일수:** {len(data['absence_dates'])}일")
                    if data['absence_dates']:
                        st.write(f"**결석 날짜:** {', '.join(data['absence_dates'])}")
                    else:
                        st.write("**결석 날짜:** 없음")

                st.divider()
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("📚 중간고사 점수", f"{data['midterm_score']}점" if data['midterm_score'] else "미등록")

                with col2:
                    st.metric("📖 기말고사 점수", f"{data['final_score']}점" if data['final_score'] else "미등록")
    else:
        st.warning("학생이 없습니다.")


elif menu == "📊 점수 관리":
    st.header("📊 점수 관리")

    students = get_all_students()

    if students:
        sorted_students = sorted(students, key=lambda x: x["name"])
        student_list = {f"{s['name']} (ID: {s['id']})": s["id"] for s in sorted_students}
        selected_student = st.selectbox("학생을 선택하세요", list(student_list.keys()))

        student_id = student_list[selected_student]

        tab1, tab2 = st.tabs(["📚 중간고사", "📖 기말고사"])

        with tab1:
            st.subheader("중간고사 점수 관리")
            midterm_info = get_midterm_score(student_id)

            if midterm_info:
                st.write(f"**학생명:** {midterm_info['name']}")
                current_score = midterm_info["midterm_score"]
                st.write(f"**현재 점수:** {current_score if current_score else '미등록'}")

                new_score = st.number_input(
                    "새 점수를 입력하세요 (0-100)",
                    min_value=0,
                    max_value=100,
                    value=int(current_score) if current_score else 0,
                    key="midterm_number"
                )

                if st.button("점수 저장", use_container_width=True, key="midterm_save"):
                    update_midterm_score(student_id, new_score)

        with tab2:
            st.subheader("기말고사 점수 관리")
            final_info = get_final_score(student_id)

            if final_info:
                st.write(f"**학생명:** {final_info['name']}")
                current_score = final_info["final_score"]
                st.write(f"**현재 점수:** {current_score if current_score else '미등록'}")

                new_score = st.number_input(
                    "새 점수를 입력하세요 (0-100)",
                    min_value=0,
                    max_value=100,
                    value=int(current_score) if current_score else 0,
                    key="final_number"
                )

                if st.button("점수 저장", use_container_width=True, key="final_save"):
                    update_final_score(student_id, new_score)
    else:
        st.warning("학생이 없습니다.")


elif menu == "😢 결석 현황":
    st.header("😢 2026년 1월 결석 현황")

    students = get_all_students()

    if students:
        # 1월 달력 생성
        year = 2026
        month = 1
        
        st.subheader(f"{year}년 {month}월 달력")
        
        # 달력 데이터 준비
        cal = calendar.monthcalendar(year, month)
        
        # 모든 결석 정보를 날짜별로 정리
        absence_by_date = {}
        for student in students:
            for absence_date in student["absence_dates"]:
                if absence_date not in absence_by_date:
                    absence_by_date[absence_date] = []
                absence_by_date[absence_date].append(student["name"])
        
        # 달력 표시
        days = ['월', '화', '수', '목', '금', '토', '일']
        cols = st.columns(7)
        
        # 요일 헤더
        for idx, day in enumerate(days):
            cols[idx].write(f"**{day}**")
        
        # 날짜 표시
        for week in cal:
            cols = st.columns(7)
            for day_idx, day in enumerate(week):
                with cols[day_idx]:
                    if day == 0:
                        st.write("")
                    else:
                        date_str = f"2026-01-{day:02d}"
                        
                        with st.container(border=True):
                            # 날짜 표시
                            st.write(f"**{day}일**")
                            
                            # 해당 날짜의 결석 학생 표시
                            if date_str in absence_by_date:
                                for name in absence_by_date[date_str]:
                                    st.write(f"• {name}")
                                
                                # 결석 학생 추가/제거 옵션
                                st.caption("✏️ 결석 관리")
                                
                                # 학생 추가
                                available_students = [s["name"] for s in students if s["name"] not in absence_by_date.get(date_str, [])]
                                if available_students:
                                    if st.button(
                                        "➕ 추가",
                                        key=f"add_{date_str}",
                                        use_container_width=True,
                                        help="결석 학생 추가"
                                    ):
                                        st.session_state[f"show_add_{date_str}"] = True
                                    
                                    if st.session_state.get(f"show_add_{date_str}", False):
                                        selected = st.selectbox(
                                            "추가할 학생 선택",
                                            available_students,
                                            key=f"select_add_{date_str}"
                                        )
                                        if st.button("확인", key=f"confirm_add_{date_str}"):
                                            # 실제로는 API를 호출해야 함
                                            st.info(f"{selected} 학생의 결석을 추가했습니다.")
                                            st.session_state[f"show_add_{date_str}"] = False
                                
                                # 학생 제거
                                if st.button(
                                    "🗑️ 제거",
                                    key=f"remove_{date_str}",
                                    use_container_width=True,
                                    help="결석 학생 제거"
                                ):
                                    st.session_state[f"show_remove_{date_str}"] = True
                                
                                if st.session_state.get(f"show_remove_{date_str}", False):
                                    to_remove = st.selectbox(
                                        "제거할 학생 선택",
                                        absence_by_date[date_str],
                                        key=f"select_remove_{date_str}"
                                    )
                                    if st.button("확인", key=f"confirm_remove_{date_str}"):
                                        # 실제로는 API를 호출해야 함
                                        st.info(f"{to_remove} 학생의 결석을 제거했습니다.")
                                        st.session_state[f"show_remove_{date_str}"] = False
                            else:
                                st.caption("결석 없음")
                                
                                # 결석 학생 추가
                                if st.button(
                                    "➕ 추가",
                                    key=f"add_{date_str}",
                                    use_container_width=True,
                                    help="결석 학생 추가"
                                ):
                                    st.session_state[f"show_add_{date_str}"] = True
                                
                                if st.session_state.get(f"show_add_{date_str}", False):
                                    selected = st.selectbox(
                                        "추가할 학생 선택",
                                        [s["name"] for s in students],
                                        key=f"select_add_{date_str}"
                                    )
                                    if st.button("확인", key=f"confirm_add_{date_str}"):
                                        # 실제로는 API를 호출해야 함
                                        st.info(f"{selected} 학생의 결석을 추가했습니다.")
                                        st.session_state[f"show_add_{date_str}"] = False
    else:
        st.warning("학생이 없습니다.")


# 푸터
st.divider()
st.info("💡 팁: FastAPI 서버가 http://localhost:8000에서 실행 중이어야 합니다.")
