Python

import datetime
import csv
import matplotlib.pyplot as plt
import os
from matplotlib import rc

# 그래프 한글 깨짐 방지 설정
rc('font', family='Malgun Gothic') # 윈도우용 맑은 고딕 설정
plt.rcParams['axes.unicode_minus'] = False

FILENAME = "exercise_records.csv"

# CSV 파일이 없으면 헤더 생성 [cite: 1]
if not os.path.exists(FILENAME):
    with open(FILENAME, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["날짜", "자전거(분)", "걷기(분)", "달리기(분)", "윗몸일으키기(개)", "팔굽혀펴기(개)", "체중(kg)", "반성"])

def add_record():
    print("\n--- 새로운 기록 추가 ---")
    date = input("날짜 (예: 2025-12-16): ")
    cycling = int(input("자전거 (분): "))
    walking = int(input("걷기 (분): "))
    running = int(input("달리기 (분): "))
    situps = int(input("윗몸일으키기 (개수): "))
    pushups = int(input("팔굽혀펴기 (개수): ")) # 오류가 있었던 괄호를 닫았습니다 [cite: 2]
    weight = float(input("현재 체중 (kg): "))
    reflection = input("오늘 운동에 대한 반성/느낀 점: ")

    with open(FILENAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, cycling, walking, running, situps, pushups, weight, reflection])

    print("기록이 성공적으로 저장되었습니다.\n")

def load_records():
    records = []
    if os.path.exists(FILENAME):
        with open(FILENAME, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader: # 기록을 하나씩 읽어옵니다 [cite: 3]
                records.append(row)
    return records

def show_summary():
    records = load_records()
    if not records:
        print("기록이 없습니다.")
        return

    print("\n=== 운동 기록 요약 ===")
    for r in records:
        # 화면에 가독성 좋게 출력합니다 [cite: 4]
        print(f"{r['날짜']} | 자전거:{r['자전거(분)']}분, 걷기:{r['걷기(분)']}분, 달리기:{r['달리기(분)']}분")
        print(f"윗몸일으키기:{r['윗몸일으키기(개)']}개, 팔굽혀펴기:{r['팔굽혀펴기(개)']}개, 체중:{r['체중(kg)']}kg")
        print(f"반성: {r['반성']}\n")

def show_weight_graph():
    records = load_records()
    if not records:
        print("기록이 없습니다.")
        return

    dates = [r['날짜'] for r in records]
    weights = [float(r['체중(kg)']) for r in records]

    plt.figure(figsize=(10, 5))
    plt.plot(dates, weights, marker='o', linestyle='-', color='b')
    plt.title("체중 변화 그래프") # 한글 제목 [cite: 5]
    plt.xlabel("날짜")
    plt.ylabel("체중 (kg)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# 메인 루프 [cite: 6]
while True:
    print("\n[ 운동 관리 프로그램 ]")
    print("1. 운동 기록 추가")
    print("2. 운동 기록 보기")
    print("3. 체중 변화 그래프 보기")
    print("4. 종료")
    choice = input("선택: ")

    if choice == "1":
        add_record()
    elif choice == "2":
        show_summary()
    elif choice == "3":
        show_weight_graph()
    elif choice == "4":
        print("프로그램을 종료합니다.") # 종료 메시지 [cite: 6]
        break
    else:
        print("잘못된 입력입니다. 다시 선택하세요.\n") # 예외 처리 [cite: 7]