# 엔드이펙터 제어 (URCaps)

> 6일 과정 [Session2 lecture1 README](../../extra/Session2_gripper_urcaps/lecture1/README.md)에서 「URCaps」와 「URCaps 파일을 로봇에서 불러오는 방법」 두 절만 옮긴 사본입니다. 그 뒤의 파이썬 실습은 원본에 있습니다. 사진은 Robotiq 그리퍼 화면입니다.

## URCaps
URCaps는 UR 로봇 시리즈를 위한 소프트웨어 프레임워크입니다. URCaps는 플러그인과 같은 역할을 하며, 사용자가 로봇의 기능을 확장하고 사용자 정의할 수 있도록 돕습니다. 이를 통해 다양한 기능을 추가하거나 기존 기능을 개선할 수 있습니다. 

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

4. 프로그램(**.script 파일**, .urp 파일 아님)을 컴퓨터로 전송합니다. 두가지 방법을 소개드립니다.

    Method #1: FileZilla 이용
    
      FileZilla Client를 설치해주세요. (다운로드 링크: https://filezilla-project.org/)

      [호스트/사용자명/비밀번호/포트]를 각각 [로봇IP/root/easybot/22] 으로 입력해주세요.

      "/programs" 경로로 이동 후 방금 작성한 프로그램의 .script 파일을 복사해주세요.


<div align="center">
  <img src="./readmeImages/FileZilla.jpg" alt="image" style="width:90%;">
</div>

 
  Method #2: USB Memory 이용

  필터를 모든프로그램으로 변경후 .script파일을 복사해주세요.


<div align="center">
  <img src="./readmeImages/urcaps_robotiq3.jpg" alt="image" style="width:90%;">
</div>


5. 에디터(VScode)에서 프로그램을 엽니다.
