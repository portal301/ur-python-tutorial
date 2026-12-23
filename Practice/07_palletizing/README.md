# 7. 팔레타이징 템플릿으로 블록 쌓기

[Practice 목차](../README.md) · 이어지는 모듈: [7. 고급명령어의 이해 및 활용 실습](../../Day2/07_advanced_commands/README.md) · 수준: 심화 · 진행: 학생 실습 (팀)

## 보여 주는 것

팔레타이징은 물건을 팔레트(받침판) 위에 줄과 층을 맞춰 쌓는 일입니다. 디팔레타이징은 반대로 쌓인 물건을 꺼내는 일입니다.

Palletizing 템플릿에서는 화면 안내에 따라 격자의 모서리 위치와 개수, 층 수, 물건 높이를 넣습니다. 그러면 블록마다 웨이포인트를 가르치지 않아도 쌓는 프로그램이 만들어집니다. 이 실습에서는 2×2 격자를 2층으로 쌓아 블록 8개를 놓습니다.

Handbook 4.9.3절 Palletizing은 이 템플릿이 「to easily program palletizing and depalletizing tasks」를 위한 것이라고 적습니다. 팔레타이징과 디팔레타이징 작업을 쉽게 프로그래밍하기 위한 템플릿이라는 뜻입니다.

## 현장에서 왜 중요한가

- 생산 라인 끝에서 완성품 상자를 팔레트에 쌓아 출하하는 작업에 이런 프로그램을 씁니다.
- 상자 크기나 쌓는 모양이 바뀌면 웨이포인트를 다시 가르치지 않고 패턴, 층, 물건 높이(Object Height)만 고칩니다.

## 준비물

- 같은 크기 블록 8개: 그리퍼로 잡을 수 있는 크기
- 종이에 그린 2×2 칸(팔레트 위치), 블록을 놓아 둘 공급 위치 표시용 테이프

## 순서

Handbook 4.9.3절의 「Creating a Palletizing Program」 단계를 이 실습에 맞춰 줄였습니다. 괄호 안 번호는 Handbook의 단계 번호입니다.

### 기본 (팀, 1~2번은 강사가 먼저 보여 줌)

1. 프로그램 탭에서 Templates 아래의 Palletizing을 누르고, Palletizing을 고릅니다(2, 3단계).
2. Pallet Properties에 이름, Feature, Object Height(블록 높이), Item Counter 이름을 넣습니다(4단계).
3. 프로그램 트리의 Patterns 노드에서 Grid를 고르고, 격자 모서리 위치와 개수(2×2)를 가르칩니다(6, 7단계). Handbook은 「All positions must be taught at the bottom of the pallet.」이라고 적습니다. 모든 위치는 팔레트 바닥 높이에서 가르친다는 뜻입니다.
4. Layers 노드에서 층을 2개로 하고 두 층 모두 3번의 패턴을 고릅니다(8단계). 층은 나중에 순서를 바꿀 수 없으므로 아래층부터 차례로 더합니다.
5. At Each Item 노드에서 At Each Item Wizard를 따라 ReferencePoint, Approach Waypoint, Exit Waypoint를 가르칩니다(9단계).
6. Tool Action 폴더에 그리퍼 열기 노드를 넣어 블록을 놓게 합니다.
7. 공급 위치에서 블록을 집는 웨이포인트와 그리퍼 닫기 노드를 Palletizing 노드 앞에 둡니다.
8. 학생 한 명이 공급 위치에 블록을 하나씩 놓고, 로봇이 8개를 쌓는지 봅니다.

### 도전

- 2층을 다른 패턴(Line)으로 바꿔 봅니다.
- 층 사이에 간지(Separator)를 넣는 설정을 켜 봅니다(6단계).
- Depalletizing으로 새 프로그램을 만들어, 쌓은 블록을 다시 꺼내 공급 위치로 옮깁니다.
- Pallet Properties의 Remember last item location을 켜고, 중간에 멈춘 뒤 다시 시작하면 어느 블록부터 하는지 봅니다(4단계).

## 안전 주의

- 층이 올라갈 때마다 놓는 높이가 Object Height만큼 올라갑니다. Object Height를 실제보다 작게 넣으면 2층 블록을 1층 블록에 눌러 넣게 됩니다(예상). 2층의 첫 실행은 속도 슬라이더 30% 이하로 합니다.
- 공급 위치에 블록을 놓는 학생은 로봇이 멈춰 있을 때만 손을 넣습니다.

## 근거

- Handbook 4.9.3절 Palletizing: 설명, Creating a Palletizing Program 2~9단계, At Each Item Wizard

## 수업 전에 교육장 로봇에서 확인할 것

- 교육장 PolyScope 버전에 Palletizing 템플릿이 있는지(Handbook은 5.19 기준).
- 교육장 그리퍼의 URCap 노드 이름. Tool Action 폴더에 넣을 노드입니다.
- Palletizing 노드가 한 번 실행될 때 블록을 몇 개 처리하는지. 그에 따라 7번의 집기 동작을 어디에 둘지 정합니다.
- 블록의 크기와 재질. 2층으로 쌓았을 때 넘어지지 않는지.
