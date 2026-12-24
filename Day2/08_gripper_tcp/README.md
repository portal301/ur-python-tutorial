# 8. 그리퍼 및 TCP 설정 실습

[2일차 목차](../README.md) · 준비된 자료: 일부

## 쓸 자료

- 티치펜던트 README
  - [8. 그리퍼 열고 닫기](../../materials/teach_pendant/README.md#8-그리퍼-열고-닫기) · [실습 5: 그리퍼 동작 확인](../../materials/teach_pendant/README.md#실습-5-그리퍼-동작-확인) (1일차 모듈 4 다음에 먼저 한다)
  - [11. (참고) 설치 탭: TCP와 페이로드](../../materials/teach_pendant/README.md#11-참고-설치-탭-tcp와-페이로드)
- URCaps 설명 ([materials/gripper_urcaps/README.md](../../materials/gripper_urcaps/README.md))
  - [URCaps](../../materials/gripper_urcaps/README.md#urcaps)
  - [URCaps 파일을 로봇에서 불러오는 방법](../../materials/gripper_urcaps/README.md#urcaps-파일을-로봇에서-불러오는-방법)

## 도전 과제

[Practice](../../Practice/README.md) 가운데 이 모듈에 이어지는 실습:

- [1. TCP를 틀리게 넣으면 펜 끝이 원을 그린다](../../Practice/01_tcp_check/README.md): 아래 「빠진 것」의 TCP 설정 실습으로 쓸 수 있다
- [3. 페이로드를 틀리게 넣으면](../../Practice/03_payload/README.md) (강사 시연)
- [8. AI가 모양을 찾고 로봇이 집기](../../Practice/08_ai_pick/README.md): 이 모듈 다음, 2일차 마지막 강사 시연

## 강사 참고

6일 과정 `pick_and_place.script` 앞부분에는 로봇에서 내보낸 설치 탭 값이 들어 있다. 설치 탭에 어떤 값이 들어가는지 볼 때 쓴다.

- [15줄 `set_tcp`](../../extra/Session2_gripper_urcaps/lecture2/scripts/pick_and_place.script#L15): TCP z 0.2387 m
- [49줄 `set_target_payload`](../../extra/Session2_gripper_urcaps/lecture2/scripts/pick_and_place.script#L49): 페이로드 0.65 kg
- [54줄 `set_tool_voltage`](../../extra/Session2_gripper_urcaps/lecture2/scripts/pick_and_place.script#L54): 툴 전압 24 V

## 고칠 것

- 티치펜던트 README 8절은 OnRobot 2FG7 노드 기준이고, URCaps 설명의 사진은 Robotiq 그리퍼 화면이다. 교육장 그리퍼를 확인한 뒤 맞춘다.
- 티치펜던트 README의 「[사진 필요]」 자리: 8절 2곳, 11절 1곳.

## 빠진 것

- TCP 설정 실습. README 11절은 「값을 바꾸지 않습니다」라고 적은 참고 절이다.
