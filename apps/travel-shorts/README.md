# 여행쇼츠제작소 앱

가상 회사 화면: 픽셀 캐릭터 직원 5명(귤실장·탐탐·글리·루마·포포)에게 대표가 지시하고, 아침 9시 검토표에서 체크박스로 확인·업로드 승인.

- 게시 주소: https://claude.ai/artifact/XxmFdvg64ap7hfUhnGwxta (slug fabb56b0-a6e1-4313-9bc5-0b9bb44eff6b)
- 저장소(db) 컬렉션: staff, orders, episodes, approvals
- Claude는 orders(지시함)를 읽어 실제 작업 후 status(접수→진행→완료/보류)와 result, staff 상태를 갱신한다.
- 데스크톱 앱으로 설치하면 D:/클로드/사업제작소/여행쇼츠제작소/지시함.json, 검토표.json 자동 저장.
