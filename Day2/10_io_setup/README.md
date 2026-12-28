# 10. I/O 설정

[2일차 목차](../README.md) · 이번 수업에서는 연결할 센서와 램프가 없어 뺐다. 아래는 나중에 쓸 자료다.

## 쓸 자료

- 티치펜던트 README [1.2 화면 위쪽 (헤더)](../../materials/teach_pendant/README.md#12-화면-위쪽-헤더) 표의 「I/O」 줄
- 슬라이드 9 ([robot_intro.pptx](../../materials/robot_intro/robot_intro.pptx)): 컨트롤 박스에 입출력(I/O) 단자가 있다
- [io_control.script](../../materials/scripts/io_control.script): 디지털 출력 2번을 켜고, 디지털 입력 2번이 켜질 때까지 기다린 뒤, 출력을 끈다. URScript 파일이지만 펜던트에서도 Set 명령과 Wait 명령으로 같은 순서를 만들 수 있다.

## 강사 참고

- 6일 과정 `pick_and_place.script` [10줄 `set_standard_digital_input_action(7, "freedrive")`](../../extra/Session2_gripper_urcaps/lecture2/scripts/pick_and_place.script#L10): 디지털 입력 7번에 프리드라이브 기능을 할당한 설치 탭 값이다.

## 빠진 것

- I/O 탭(PolyScope 5.19 Software Handbook 7장)과 설치 탭의 I/O 설정(5.4절) 실습 전부.
- 교육장 실습대에 버튼, 램프, 센서 같은 I/O 장치가 연결되어 있는지 확인해야 한다.
