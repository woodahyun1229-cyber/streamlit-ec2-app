# 📝 SQL 연습 도우미

> **오픈소스소프트웨어실습 실습 3 - EC2 배포** | 학번: 2024404092 | 이름: 우다현

---

## 프로젝트 소개

SQL 명령어를 참고하고, 간단한 쿼리 구문 확인을 할 수 있는 Streamlit 웹 앱입니다.  
AWS EC2 환경에 배포하여 외부에서 접속할 수 있도록 구성했습니다.

---

## 주요 기능

| 기능 | 설명 |
|------|------|
| SQL 명령어 참고 | SELECT, INSERT, UPDATE, DELETE, JOIN, GROUP BY 문법 및 예시 확인 |
| SQL 쿼리 입력 | 사용자가 작성한 SQL 쿼리의 기본 구문 체크 |

---

## 실행 방법

```bash
# 1. 저장소 클론
git clone https://github.com/woodahyun1229-cyber/streamlit-ec2-app.git
cd streamlit-ec2-app

# 2. 가상환경 생성
python3 -m venv venv
source venv/bin/activate

# 3. 의존성 설치
pip install -r requirements.txt

# 4. 실행
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

---

## EC2 배포

- AWS Learner Lab EC2 인스턴스에서 실행
- 보안 그룹 인바운드 규칙에 포트 8501 허용
- `http://<EC2-퍼블릭-IP>:8501` 으로 접속

---

## 프로젝트 구조

```
streamlit-ec2-app/
├── app.py              # 메인 Streamlit 앱
├── requirements.txt    # 의존성
├── .gitignore          # Git 제외 파일
└── README.md           # 프로젝트 설명
```
