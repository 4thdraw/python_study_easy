import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

file_path = './원본/한국언론진흥재단_뉴스빅데이터_메타데이터_노인_20011231.csv'  # 파일명을 여기에 적어주세요.
df = pd.read_csv(file_path, encoding='cp949')
category_counts = df["통합 분류1"].value_counts()
 
'''
통합 분류의 값이 지역-강원 이런식으로 생겼어, 
-구분자 앞의 부분만 추출해서 시리즈 만들어서 콘솔창에 찍어야해
'''
new_series = category_counts.copy() # 복사본 만들기
new_series = category_counts.index.str.split('-').str[0].value_counts() 

'''
카테고리 집계가 아님 , 카테고리 유니크하게 처리하고 기사들을 집계하는거지
대분류 집계를 원한거야 
'''

main_categories = category_counts.index.str.split('-').str[0]
new_series = category_counts.groupby(main_categories).sum()

'''
씨본으로 막대시각화 부탁하고 범례 꼭 필요해
'''

# 1. 데이터 정렬 (기사 건수가 많은 순으로 정렬)
plot_data = new_series.sort_values(ascending=False).reset_index()
plot_data.columns = ['대분류', '기사건수']

# 2. 그래프 스타일 및 크기 설정
plt.figure(figsize=(10, 6))
# 파이썬 가상환경 버전 고려해야함
sns.set_theme(style="whitegrid", font="Malgun Gothic") # 씨본 테마 적용

# 3. 막대그래프 그리기 (hue에 '대분류'를 지정해야 세련된 색상 분할과 범례 생성이 가능합니다)
ax = sns.barplot(
    x='대분류', 
    y='기사건수', 
    hue='대분류', 
    data=plot_data, 
    palette='Set2',       # 세련된 파스텔톤 색상 조합
    legend=True          # 범례 활성화
)

# 4. 그래프 디테일 설정 (제목 및 축 이름)
plt.title('대분류별 뉴스 보도량 현황', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('사회적 기사 범주', fontsize=12)
plt.ylabel('기사 건수 (건)', fontsize=12)

# 5. 범례(Legend) 위치 및 스타일 세부 조정
plt.legend(title='기사 카테고리', bbox_to_anchor=(1.05, 1), loc='upper left')

# 6. 막대 위에 실제 숫자(값) 표시해주기 (보고서용 디테일)
for p in ax.patches:
    if p.get_height() > 0: # 값이 있는 경우만 표시
        ax.annotate(
            f"{int(p.get_height()):,}", 
            (p.get_x() + p.get_width() / 2., p.get_height()), 
            ha='center', va='center', 
            xytext=(0, 8), 
            textcoords='offset points',
            fontsize=10, fontweight='bold'
        )

plt.tight_layout()
plt.show()