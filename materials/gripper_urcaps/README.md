# 엔드이펙터 제어 (URCaps)

> 화면으로 보는 순서는 [Day1/day1_v2.pptx](../../Day1/day1_v2.pptx)의 「URCaps가 설치되어 있는지 확인」과 [Day2/day2_v2.pptx](../../Day2/day2_v2.pptx)의 「함수 알아내기」에 있습니다.
>
> 6일 과정 [Session2 lecture1 README](../../extra/Session2_gripper_urcaps/lecture1/README.md)에서 「URCaps」와 「URCaps 파일을 로봇에서 불러오는 방법」 두 절을 옮긴 사본이고, 「URCaps 설치하기」는 새로 쓴 절입니다. 그 뒤의 파이썬 실습은 원본에 있습니다. 사진은 Robotiq 그리퍼 화면입니다.

## URCaps
URCaps는 UR 로봇 시리즈를 위한 소프트웨어 프레임워크입니다. URCaps는 플러그인과 같은 역할을 하며, 사용자가 로봇의 기능을 확장하고 사용자 정의할 수 있도록 돕습니다. 이를 통해 다양한 기능을 추가하거나 기존 기능을 개선할 수 있습니다. 

## URCaps 설치하기 (로봇마다 한 번)

> 이 절은 새로 쓴 것입니다. 메뉴 순서는 PolyScope 5 설명서와 5.26 가상 로봇 화면으로 확인했고, OnRobot 파일을 실제로 설치해 보지는 않았습니다.

먼저 설치할 필요가 있는지 봅니다. 프로그램 탭의 노드 목록에서 `URCaps`를 펼쳐 그리퍼 명령이 보이면 이미 설치된 것이므로 여기서 끝냅니다.

1. 한 번만: PC에서 [OnRobot 다운로드 페이지](https://df.onrobot.com/)의 Universal Robots용 URCap을 받습니다. 압축 파일이면 풀어서 `.urcap` 파일을 USB 메모리에 복사합니다. 파일 하나로 모든 로봇에 설치합니다.
2. 티치펜던트에서 작업 중인 프로그램을 저장하고 USB를 꽂습니다.
3. 오른쪽 위 `≡` → `설정` → `시스템` → `URCaps`를 엽니다.
4. 예전 버전의 OnRobot URCap이 있으면 고른 뒤 `-`로 지웁니다.
5. `+`를 누르고 USB의 `.urcap` 파일을 골라 `열기`를 누릅니다.
6. `다시 시작`을 누릅니다. 티치펜던트 화면이 꺼졌다 다시 켜집니다.
7. 같은 화면의 활성 URCaps에서 초록 표시를 확인하고 USB를 빼서 다음 로봇으로 갑니다.
8. 로봇마다 설치 탭의 URCaps → OnRobot 설정에서 그리퍼가 연결되었는지 확인합니다.

- 스크립트 앞부분의 그리퍼 명령 모음은 티치펜던트에서 내보낸 것이라, 로봇에 설치된 URCap 버전이 다르면 동작하지 않을 수 있습니다. 로봇마다 같은 파일을 설치합니다.
- 근거: [PolyScope 5 설명서](https://www.universal-robots.com/manuals/EN/PDF/SW5_24/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf), [OnRobot 업데이트 안내](https://onrobot.com/sites/default/files/documents/how-to-update-software.txt)

## URCaps 파일을 로봇에서 불러오는 방법
0. URCaps 기능이 정상적으로 동작하는지 확인합니다.
<div align="center">
  <img src="./readmeImages/urcaps_robotiq.jpg" alt="image" style="width:90%;">
</div>

1. Polyscope에서 새 프로그램을 생성합니다.

2. 프로그램에 URCaps 관련 노드를 추가합니다.
<div align="center">
  <img src="./readmeImages/urcaps_robotiq2.jpg" alt="image" style="width:90%;">
</div>

3. 프로그램을 저장합니다.

4. 프로그램(**.script 파일**)을 컴퓨터로 전송합니다. 두가지 방법을 소개드립니다.

    Method #1: FileZilla 이용
    
      FileZilla Client를 설치해주세요. (다운로드 링크: https://filezilla-project.org/)

      [호스트/사용자명/비밀번호/포트]를 각각 [로봇IP/root/easybot/22] 으로 입력해주세요.

      "/programs" 경로로 이동 후 방금 작성한 프로그램의 .script 파일을 복사해주세요.


<div align="center">
  <img src="./readmeImages/FileZilla.jpg" alt="image" style="width:90%;">
</div>

 
  Method #2: USB Memory 이용

  필터를 `모든 파일`로 변경 후 .script파일을 복사해주세요.


<div align="center">
  <img src="./readmeImages/urcaps_robotiq3.jpg" alt="image" style="width:90%;">
</div>


5. 에디터(VScode)에서 프로그램을 엽니다.
