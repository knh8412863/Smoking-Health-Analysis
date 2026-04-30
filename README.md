# 🚬 흡연 여부 데이터 분석을 통한 건강 인사이트 도출

건강검진 데이터를 기반으로 흡연자와 비흡연자의 건강 지표 차이를 탐색하고, 
흡연 여부와 관련성이 높은 요인을 도출한 데이터 분석 프로젝트입니다.

---

## 🗂️ 프로젝트 정보

- 주제: 흡연 여부 데이터 분석을 통한 건강 인사이트 도출
- 기간: 2026.01.20 ~ 2026.01.21 (2일)
- 목표: 흡연 여부에 따라 달라지는 건강 지표를 비교하고, 시각화와 통계 분석을 통해 건강 인사이트 도출
- 팀원: 김나현, 김서영

## ✨ 분석 목표

- 흡연자와 비흡연자 간 건강 지표 차이 분석
- 주요 변수의 분포, 상관관계, 통계적 유의성 확인
- 시각화를 통한 흡연 관련 건강 인사이트 정리
- 향후 흡연 여부 예측 모델 개발을 위한 기초 분석 기반 마련

## 🗂️ 데이터

- 파일: `data/smoking_health_data.csv`
- 데이터 파일은 GitHub에 업로드하지 않습니다. 실행 전 `smoking_health_data.csv` 파일을 직접 `data/` 폴더에 넣어주세요.
- 크기: 7,000행, 18개 컬럼
- 주요 컬럼:
  - 인구/신체 정보: `나이`, `키(cm)`, `몸무게(kg)`, `BMI`
  - 건강검진 지표: `공복 혈당`, `혈압`, `중성 지방`, `콜레스테롤`, `헤모글로빈`, `간 효소율`
  - 구강 건강: `충치`
  - 타깃 변수: `label` (`0`: 비흡연자, `1`: 흡연자)

## 🗂️ 프로젝트 구조

```text
Smoking-Health-Analysis/                  # 프로젝트 루트 폴더
├── data/                                 # 분석에 사용하는 원본 데이터 폴더
│   ├── .gitkeep                          # 빈 data 폴더를 Git에 유지하기 위한 파일
│   └── smoking_health_data.csv           # 흡연 여부 및 건강검진 지표 데이터, GitHub 업로드 제외
├── notebooks/                            # 분석 과정과 결과를 담은 Jupyter Notebook
│   ├── 1.1_흡연여부데이터.ipynb              # 데이터 구조 확인, 전처리, 분포 탐색
│   └── 1.2_데이터분석.ipynb                 # 가설 검정, 관계 분석, 결론 도출
├── src/                                  # 재사용 가능한 Python 분석 코드
│   ├── __init__.py                       # src 패키지 초기화 파일
│   ├── data_loader.py                    # CSV 데이터 로딩 함수
│   ├── preprocessing.py                  # 파생 변수 생성 및 전처리 함수
│   ├── analysis.py                       # 결측치, 상관관계, 통계 검정 함수
│   └── visualization.py                  # 그래프 한글 폰트 자동 설정 함수
├── .gitignore                            # Git에 올리지 않을 캐시/환경 파일 설정
├── requirements.txt                      # 프로젝트 실행에 필요한 Python 라이브러리
└── README.md                             # 프로젝트 소개 및 실행 안내 문서
```

`notebooks/` - 전체 분석 흐름과 실행 결과를 보여주는 Jupyter Notebook
`src/` - 노트북에서 import해 사용하는 데이터 로딩, 전처리, 분석, 시각화 보조 함수


---


## ⚙️ 실행 방법

1. 저장소 내려받기

```bash
git clone https://github.com/knh8412863/Smoking-Health-Analysis.git
cd Smoking-Health-Analysis
```

2. 가상환경을 만들고 필요한 라이브러리 설치

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Jupyter Notebook 실행

```bash
jupyter notebook
```

4. 아래 순서로 노트북 실행

- `notebooks/1.1_흡연여부데이터.ipynb`: 데이터 구조 확인, 기본 전처리, 분포 탐색
- `notebooks/1.2_데이터분석.ipynb`: 가설 수립, 단변량/이변량 분석, 관계 정리, 결론 도출

각 노트북은 상단 셀에서 `src` 모듈을 import해 데이터 로딩, 전처리, 한글 폰트 설정을 공통 함수로 처리합니다.



## 🗺️ 데이터 경로

노트북에서는 아래 경로를 기준으로 데이터를 불러옵니다.

```python
DATA_PATH = PROJECT_ROOT / "data" / "smoking_health_data.csv"
health_data = load_smoking_health_data(DATA_PATH)
```

따라서 `smoking_health_data.csv` 파일은 반드시 `data/` 폴더 안에 위치해야 합니다. 이 CSV 파일은 `.gitignore`의 `data/*` 설정으로 GitHub에는 올라가지 않습니다.

`src/data_loader.py`와 `src/preprocessing.py`를 사용하면 Python 코드에서도 동일한 데이터 로딩 및 기본 전처리를 재사용할 수 있습니다.

```python
from src.data_loader import load_smoking_health_data
from src.preprocessing import prepare_analysis_data

health_data = load_smoking_health_data()
health_data = prepare_analysis_data(health_data)
```

그래프의 한글 폰트는 `src/visualization.py`의 `setup_korean_font()` 함수가 운영체제에 맞게 자동 설정합니다.

---


## ✨ 주요 분석 내용

- BMI와 나이를 기준으로 체중 상태 및 연령대 파생 변수 생성
- 흡연 여부에 따른 헤모글로빈, 중성 지방, 공복 혈당, 충치 등의 차이 확인
- 주요 건강 지표 간 상관관계 시각화
- 흡연 여부와 건강 지표의 관계를 바탕으로 핵심 인사이트 정리

## ✨ 분석 결과 요약

- 흡연 여부는 헤모글로빈, 중성 지방 등 일부 대사 관련 지표와 비교적 뚜렷한 관계를 보였습니다.
- 중성 지방과 공복 혈당은 함께 상승하는 경향이 있어 대사 건강 관점에서 추가 해석이 필요합니다.
- 충치는 상관계수만으로는 약한 관계처럼 보일 수 있으나, 흡연자 집단에서 더 높은 발생 비율이 관찰되었습니다.


---


## 🛠️ 사용 기술

- Python
- pandas, numpy
- matplotlib, seaborn
- scipy, statsmodels
- Jupyter Notebook

---
