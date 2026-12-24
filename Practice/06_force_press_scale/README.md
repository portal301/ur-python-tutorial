# 6. 저울을 정해진 힘으로 누르기

[Practice 목차](../README.md) · 이어지는 모듈: [7. 고급명령어의 이해 및 활용 실습](../../Day2/07_advanced_commands/README.md) · 수준: 심화 · 진행: 강사 시연 뒤 학생 실습

## 보여 주는 것

지금까지 만든 프로그램은 로봇 끝이 「어디로 갈지」(위치)를 정했습니다. Force 템플릿은 로봇 끝이 「얼마나 세게 누를지」(힘)를 정합니다. 로봇 끝이 디지털 저울을 누르게 하고, 힘 값을 바꾸면 저울 숫자가 따라 바뀌는 것을 봅니다.

Handbook 4.9.2절 Force는 「Force mode is suited to applications where the actual TCP position along a predefined axis is not important, but instead a desired force along that axis is required.」라고 적습니다. 정한 축 방향으로 TCP가 정확히 어디 있는지보다, 그 방향으로 원하는 힘을 내는 것이 중요한 작업에 맞는다는 뜻입니다.

로봇은 툴 플랜지에 들어 있는 힘/토크 센서로 힘을 잽니다. 이 센서는 UR3e 데이터시트의 「Force sensing, tool flange」 항목에서 확인했습니다.

## 현장에서 왜 중요한가

- 위치만 정해서 누르면 작업물 높이가 몇 mm만 달라도 누르는 힘이 크게 달라집니다. Force 모드는 작업물 높이가 달라도 정한 힘으로 누릅니다.
- 이런 작업에 씁니다: 표면 연마, 부품 끼워 넣기, 가공한 모서리의 거스러미 제거(디버링). Handbook은 Force 모드 종류 가운데 Motion을 설명하면서 디버링을 예로 듭니다.
- 센서로 낸 힘과 실제 힘이 다를 수 있습니다. Handbook 4.9.2절의 NOTICE는 실제 힘이 요청한 힘보다 작으면 `get_tcp_force()`로 실제 힘을 읽어 보정하라고 적습니다. 저울 숫자와 설정값의 차이가 이 내용을 보여 줍니다.

## 준비물

- 디지털 주방 저울(최대 5 kg, 1 g 단위)
- 로봇 끝과 저울 접시 사이에 둘 고무 패드나 나무 블록
- 도전: 두께 10 mm, 20 mm 블록

## 힘과 저울 숫자

저울에 1 kg 물체를 올리면 저울을 누르는 힘은 약 9.8 N입니다. 저울은 누르는 힘을 9.8로 나눠 kg으로 보여 줍니다. 그래서 로봇이 10 N으로 누르면 저울은 약 1.02 kg(10 ÷ 9.8)을 보여야 합니다.

| 설정 힘 | 저울에 보여야 할 값 |
|---|---|
| 5 N | 약 0.51 kg |
| 10 N | 약 1.02 kg |
| 15 N | 약 1.53 kg |
| 20 N | 약 2.04 kg |

## 미리 만들어 둘 프로그램 (강사)

1. 그리퍼를 닫고, 저울 위 패드에서 20 mm 위로 가는 MoveJ 웨이포인트를 둡니다. 이 웨이포인트에는 블렌드를 넣지 않습니다.
2. 프로그램 탭 > Templates > Force 노드를 넣습니다.
   - Feature: Tool(툴 좌표계). 툴이 아래를 향하면 툴의 z축도 아래를 향합니다.
   - Force mode type: Simple. Handbook에 따르면 Simple은 한 축만 힘 제어를 하고, 힘은 고른 Feature의 z축 방향으로 냅니다.
   - Force: 10 N
   - Speed limits: 작게 둡니다(예: 20 mm/s). Handbook은 이 값이 물체에 닿기 전까지 그 축 방향으로 움직이는 최대 속도라고 적습니다.
3. Force 노드 안에 Wait 5초를 넣습니다.
4. Force 노드 뒤에 위로 50 mm 올라가는 MoveL을 넣습니다.

처음 실행하기 전에 Force 노드의 Test 버튼으로 힘의 방향을 확인합니다. Handbook 4.9.2절의 「Test force settings」는 Test를 켜고 펜던트 뒷면의 프리드라이브 버튼을 누르면 로봇이 그 Force 명령에 도달한 것처럼 움직인다고 적습니다. 한 손으로 로봇 끝을 잡고 어느 방향으로 움직이는지 봅니다.

## 순서

### 기본 (강사 시연 뒤 학생이 값 바꾸기)

1. 패드를 올린 채로 저울을 0으로 맞춥니다.
2. 10 N으로 실행하고 저울 숫자를 칠판에 적습니다.
3. 학생이 Force 값을 5, 10, 15, 20 N으로 바꿔 가며 실행하고, 표에 「설정 힘(N) / 저울(kg) / 저울 × 9.8(N)」을 적습니다.
4. 설정값과 저울 값이 얼마나 다른지 이야기합니다.

### 도전

1. 저울 패드 위에 10 mm 블록을 올리고, 프로그램을 바꾸지 않고 다시 실행합니다(저울은 다시 0으로 맞춤).
2. 20 mm 블록으로 한 번 더 합니다.
3. 누르는 높이가 달라져도 저울 숫자가 같게 나오는지 봅니다.

## 안전 주의

- 힘은 저울 최대 하중의 절반을 넘지 않게 합니다. 5 kg 저울이면 24 N 이하입니다.
- Handbook 4.9.2절의 WARNING: Force 모드에 들어가기 직전에 급하게 감속하지 않고, Force 모드 중에 급하게 가속하지 않고, Force 모드에 들어가기 전에 힘 제어 축과 평행하게 움직이지 않습니다. 그래서 1번 웨이포인트에서 로봇이 완전히 멈춘 뒤 Force 노드가 시작되게 합니다.
- 학생 손은 저울과 로봇 끝 사이에 넣지 않습니다.

## 근거

- Handbook 4.9.2절 Force: 설명, WARNING, Feature selection, Force mode type(Simple, Frame, Point, Motion), Force value selection(N 단위)과 NOTICE, Speed limits, Test force settings
- UR3e 데이터시트: Force sensing, tool flange

## 수업 전에 교육장 로봇에서 확인할 것

- Feature를 Tool로 두었을 때 + 값이 아래로 누르는지(Test 버튼으로 확인).
- 로봇이 누르는 동안 저울 숫자가 멈춰 있어 읽을 수 있는지.
- 설정값과 저울 값이 얼마나 다른지. 수업에서 이 차이를 설명합니다.
- 교육장 PolyScope 버전에 Force 템플릿과 Test 버튼이 있는지.
