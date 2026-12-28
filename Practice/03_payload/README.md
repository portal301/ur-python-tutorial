# 3. 페이로드를 틀리게 넣으면

[Practice 목차](../README.md) · 이어지는 모듈: [6. 그리퍼 및 TCP 설정 실습](../../Day2/06_gripper_tcp/README.md) · 수준: 기초 · 진행: 함께 보기

## 보여 주는 것

페이로드는 툴 플랜지에 달린 것 전체의 무게입니다. Handbook 4.7.10절 Set Payload는 「the combined weight of everything attached to the robot tool flange」라고 적습니다. 그리퍼와 그리퍼가 잡은 물체가 모두 들어갑니다.

- 페이로드를 실제보다 가볍거나 무겁게 넣고 프리드라이브를 하면, 손을 대지 않아도 팔이 내려가거나 올라가려 할 수 있습니다. [티치펜던트 README 11절](../../materials/teach_pendant/README.md#11-참고-설치-탭-tcp와-페이로드) 표는 페이로드가 틀리면 「프리드라이브 때 로봇이 저절로 움직이거나, 보호 정지가 자주 걸림」이라고 적습니다. Handbook에는 이 움직임이 나오지 않으므로 수업 전에 실물로 확인합니다.
- 도전에서는 로봇이 네 자세에서 측정해 페이로드를 스스로 계산합니다(Payload Estimation Wizard).

## 현장에서 왜 중요한가

- Handbook 4.7.10절은 「Setting the payload correctly ensures optimal motion performance and avoids robot stops.」라고 적습니다. 페이로드가 맞아야 로봇이 제대로 움직이고, 로봇 정지(보호 정지)가 걸리지 않는다는 뜻입니다.
- 물건을 집는 작업에서는 페이로드를 작업 중에 바꿉니다. Handbook 4.7.10절의 예는 그리퍼가 닫힌 뒤 움직이기 전에 Set Payload로 물체 무게를 더하고, 물체를 놓은 뒤 다시 Set Payload로 되돌리는 것입니다.

## 준비물

- 무게를 아는 물체 1개: 500 g 안팎, 그리퍼로 잡을 수 있는 것(예: 물을 채운 작은 플라스틱 병)
- 디지털 저울: 물체 무게를 수업 전에 잼

## 순서

1일차 수업(PPT의 「페이로드 확인 순서」)에서는 값을 바꾸지 않고 예상만 합니다. 아래 순서는 교육장의 허락을 받고 강사가 따로 보여 줄 때 씁니다.

### 기본 (함께 보기)

1. 설치 탭 > General > Payload 화면을 사진으로 찍어 둡니다(질량, 무게중심 CX·CY·CZ).
2. 프리드라이브로 팔을 옮긴 뒤 놓아, 팔이 그 자리에 멈추는 것을 먼저 보여 줍니다. 프리드라이브 버튼과 손의 순서는 [모듈 4](../../Day1/04_jog_freedrive/README.md)의 「프리드라이브 순서」대로 합니다.
3. 페이로드 질량을 실제보다 0.5 kg 작게 넣습니다(0 kg보다 작게는 넣지 않습니다).
4. 프리드라이브를 켜고 팔을 받친 손의 힘을 조금씩 뺍니다. 팔이 아래로 내려가려 하는지 봅니다.
5. 질량을 실제보다 0.5 kg 크게 넣고 4번을 다시 합니다. 팔이 위로 올라가려 하는지 봅니다.
6. 질량을 1번 사진의 값으로 되돌립니다.

### 도전: 로봇이 페이로드를 계산하게 하기

Handbook 5.2절 Payload의 Payload Estimation 방법입니다.

1. 설치 탭 > General > Payload에서 페이로드를 하나 새로 추가합니다. 원래 페이로드는 건드리지 않습니다.
2. Measure를 누르고 Payload Estimation Wizard에서 Next를 누릅니다.
3. 안내에 따라 네 자세를 차례로 정합니다. 로봇이 자세마다 무게를 측정합니다.
4. Finish 전에 결과를 확인합니다. 그리퍼만 단 상태의 질량을 적습니다.
5. 그리퍼로 물체를 잡고 1~4번을 다시 합니다. 두 질량의 차이를 저울로 잰 물체 무게와 비교합니다.

Handbook이 적은 측정 요령: 네 자세의 TCP 위치를 서로 최대한 다르게 하고, 짧은 시간 안에 측정하고, 측정 전과 측정 중에 툴이나 물체를 당기지 않습니다.

## 안전 주의

- 질량 차이는 0.5 kg에서 시작합니다. 차이가 클수록 팔이 더 빨리 움직일 수 있습니다(예상, 실물 확인).
- 기본 4·5번 동안 학생은 표시한 관찰 구역 밖에서 봅니다.
- 바꾼 페이로드로 프로그램을 실행하지 않습니다. 실습이 끝나면 바로 되돌립니다.

## 근거

- Handbook 4.7.10절 Set Payload: 페이로드의 정의, 맞게 넣어야 하는 이유, 집기 작업의 예
- Handbook 5.2절 Payload: 기본 페이로드, 무게중심, Payload Estimation Wizard와 측정 요령
- [티치펜던트 README 11절](../../materials/teach_pendant/README.md#11-참고-설치-탭-tcp와-페이로드)

## 수업 전에 교육장 로봇에서 확인할 것

- 기본 4·5번의 움직임이 실제로 보이는지, 얼마나 빠른지.
- 설치 탭 페이로드를 바꿔도 되는지, 바꾼 설치를 저장하지 않고 끝낼 수 있는지.
- 교육장 그리퍼의 URCap이 페이로드를 따로 정하는지. OnRobot 그리퍼는 `rg2ft_payload_set` 같은 함수로 페이로드를 바꿉니다([6일 과정 Session5 4_pick_and_place README 1.1절](../../extra/Session5_AI_robot/4_pick_and_place/README.md#11-그리퍼를-여닫는-스크립트-day2-복습)).
- 교육장 PolyScope 버전에 Payload Estimation Wizard가 있는지(Handbook은 5.19 기준).
