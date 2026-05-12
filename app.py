import streamlit as st

# ─────────────────────────────────────────────
# 페이지 설정
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="SQL 연습 도우미",
    page_icon="📝",
    layout="centered",
)

# ─────────────────────────────────────────────
# 학생 정보 헤더
# ─────────────────────────────────────────────
st.markdown("""
<div style="background: linear-gradient(135deg, #1e3a5f, #2d6a9f);
            color: white; padding: 18px 24px; border-radius: 12px; margin-bottom: 20px;">
    <h2 style="margin:0;">📝 SQL 연습 도우미</h2>
    <p style="margin:4px 0 0 0; font-size:14px; opacity:0.85;">
        학번: 2024404092 | 이름: 우다현 | 오픈소스소프트웨어실습
    </p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SQL 참고 자료
# ─────────────────────────────────────────────
SQL_REFERENCE = {
    "SELECT": {
        "설명": "테이블에서 데이터를 조회합니다.",
        "문법": "SELECT 컬럼1, 컬럼2 FROM 테이블명 WHERE 조건;",
        "예시": "SELECT Sname, Dept FROM STUDENT WHERE Year = 3;",
    },
    "INSERT": {
        "설명": "테이블에 새로운 행을 삽입합니다.",
        "문법": "INSERT INTO 테이블명 (컬럼1, 컬럼2) VALUES (값1, 값2);",
        "예시": "INSERT INTO STUDENT (Sno, Sname, Year, Dept) VALUES (600, '김영호', 4, '컴퓨터');",
    },
    "UPDATE": {
        "설명": "테이블의 기존 데이터를 수정합니다.",
        "문법": "UPDATE 테이블명 SET 컬럼 = 값 WHERE 조건;",
        "예시": "UPDATE ENROL SET Final = Final + 5 WHERE Sno = 100;",
    },
    "DELETE": {
        "설명": "테이블에서 행을 삭제합니다.",
        "문법": "DELETE FROM 테이블명 WHERE 조건;",
        "예시": "DELETE FROM STUDENT WHERE Sno = 600;",
    },
    "JOIN": {
        "설명": "두 개 이상의 테이블을 연결하여 조회합니다.",
        "문법": "SELECT ... FROM 테이블1 JOIN 테이블2 ON 조건;",
        "예시": "SELECT S.Sname, E.Grade FROM STUDENT S JOIN ENROL E ON S.Sno = E.Sno;",
    },
    "GROUP BY": {
        "설명": "특정 컬럼을 기준으로 그룹화하여 집계합니다.",
        "문법": "SELECT 컬럼, 집계함수 FROM 테이블명 GROUP BY 컬럼;",
        "예시": "SELECT Dept, COUNT(*) FROM STUDENT GROUP BY Dept;",
    },
}

# ─────────────────────────────────────────────
# 탭 구성
# ─────────────────────────────────────────────
tab1, tab2 = st.tabs(["🔍 SQL 명령어 참고", "✏️ SQL 쿼리 입력"])

# ─── 탭 1: SQL 참고 ───
with tab1:
    st.subheader("SQL 명령어 참고")
    selected_cmd = st.selectbox("명령어를 선택하세요:", list(SQL_REFERENCE.keys()))

    if selected_cmd:
        info = SQL_REFERENCE[selected_cmd]
        st.markdown(f"**📖 설명:** {info['설명']}")
        st.code(info["문법"], language="sql")
        st.markdown("**💡 예시:**")
        st.code(info["예시"], language="sql")

# ─── 탭 2: SQL 쿼리 입력 ───
with tab2:
    st.subheader("SQL 쿼리 작성 연습")
    st.caption("SQL 쿼리를 입력하면 기본적인 구문 확인을 해줍니다. (실습 4에서 FastAPI 백엔드와 연동 예정)")

    user_query = st.text_area(
        "SQL 쿼리를 입력하세요:",
        height=120,
        placeholder="예: SELECT * FROM STUDENT WHERE Year = 3;",
    )

    if st.button("📋 구문 확인", type="primary"):
        if not user_query.strip():
            st.warning("쿼리를 입력해 주세요.")
        else:
            query_upper = user_query.strip().upper()

            # 간단한 구문 체크
            errors = []
            if not any(query_upper.startswith(cmd) for cmd in ["SELECT", "INSERT", "UPDATE", "DELETE", "CREATE", "DROP", "ALTER"]):
                errors.append("SQL 명령어(SELECT, INSERT, UPDATE, DELETE 등)로 시작해야 합니다.")
            if not user_query.strip().endswith(";"):
                errors.append("세미콜론(;)으로 끝나는 것을 권장합니다.")
            if query_upper.startswith("SELECT") and "FROM" not in query_upper:
                errors.append("SELECT 문에는 FROM 절이 필요합니다.")

            if errors:
                st.error("⚠️ 구문 체크 결과:")
                for e in errors:
                    st.markdown(f"- {e}")
            else:
                st.success("✅ 기본 구문이 올바릅니다!")

            st.markdown("---")
            st.markdown("**입력한 쿼리:**")
            st.code(user_query, language="sql")

# ─────────────────────────────────────────────
# 푸터
# ─────────────────────────────────────────────
st.markdown("---")
st.caption("오픈소스소프트웨어실습 | 실습 3 - EC2 배포 | © 2026")
