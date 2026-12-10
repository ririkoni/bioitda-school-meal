# 바이오잇다 학교 식단 알레르기 표시 프로젝트

학교 공개 식단표의 메뉴, 알레르기 표시번호, 과민원과 출처를 연결하는 FATO 확장 프로젝트입니다. 대구진천초등학교의 2026년 11월 2일부터 6일까지 공개된 계획 식단을 대상으로 합니다.

**인스턴스는 온톨로지 파일에 포함되어 있습니다.** `ontology/bioitda_ext.ttl`이 스키마와 사례 데이터를 함께 담는 유일한 전체 KG 파일입니다. data 폴더와 별도의 중복 본체 사본은 두지 않았습니다.

최종 제출용 자료입니다. OntoClean D는 역사적 기록 해석으로 판정하였으며 팀 자체 기여분의 라이선스는 CC BY 4.0입니다. 버전 관리 속성은 아직 구현하지 않았습니다. 실제 음식의 성분 검사, 교차접촉 또는 개인별 섭취 안전성을 판정하지 않습니다. 미표시를 성분 부재로 해석하지 않습니다.

## 폴더 구성

```text
README.md
index.html                       Pages 진입 페이지
docs/index.html                  공개 안내 페이지
ontology/bioitda_ext.ttl          확장 모듈과 KG 인스턴스
shapes/bioitda_shapes.ttl         날짜 및 과민원 경로 일치 Shape
shapes/bioitda_dctap.csv          날짜 규칙의 DCTAP 표
shapes/test/bioitda_ped_valid.ttl  PED 정상 사례
shapes/test/bioitda_ped_violations.ttl PED 의도적 불일치 사례
shapes/test/bioitda_valid.ttl     정상 최소 사례
shapes/test/bioitda_violations.ttl 의도적 날짜 누락 사례
report/                          평가리포트, 질의, 캡처 및 상세 실행 기록
```

시험 데이터는 ontology의 실제 KG와 합치지 않습니다. 위반 파일의 주석에 menuDate를 제거했음을 적었습니다. 선택 항목인 DCTAP CSV도 포함했습니다. 기존 날짜 Shape에서 12월 8일 재구성한 표이며 과거 원본 CSV라고 표시하지 않았습니다. 복합 경로 PED는 DCTAP 핵심 열로 표현되지 않아 SHACL에 직접 작성했습니다. shapes/bioitda_dctap_설명.txt에 매핑을 설명했습니다. data/는 수업 안내에 따라 별도 인스턴스 파일이 있는 경우에만 구성하며 본 제출은 합본 방식입니다.

## 데이터와 CQ

자체 클래스 10개, 자체 객체 속성 8개, 데이터 속성 5개입니다. 사례는 일별 식단 5건, 메뉴 항목 31건, 표시 기록 83건, 코드 항목 12개이며 관련 유형 기준 개체는 총 147개입니다. Wikidata 참고 링크 3개는 올바른 entity IRI로 저장되어 있습니다.

신규 CQ는 report/KR-CQ1.rq부터 KR-CQ5.rq입니다. 실행 시 사용하는 변수와 값은 report/CQ_실행조건.txt에 있습니다. 기존 FATO CQ의 코드와 출력은 report/FATO_CQ_reproduction.ipynb에 보존했습니다. 위키데이터 라벨 질의는 report/Wikidata-labels.rq입니다.

CQ1의 일별 메뉴 수는 7, 6, 6, 6, 6건으로 총 31건입니다. CQ2의 지정 메뉴 표시는 5, 6, 9, 18이며 CQ3의 대두 표시 메뉴는 18건입니다. CQ4의 일별 과민원 수는 11, 9, 10, 8, 7종이고 CQ5는 선택한 표시의 날짜와 출처 1건을 반환했습니다. 선택한 입력 조건에서 확인한 결과이며 원문 전체의 독립적인 전사 정확성 검증은 아닙니다.

## 평가리포트와 증거

report의 한국어 PDF는 OntoClean 표와 판단 수정, OOPS 수용과 반박 근거, Shape와 CQ 연결 표, 정상 및 위반 데이터의 결과, Wikidata 조회와 해석을 담습니다. SHACL 정상·위반 화면은 11월 27일 실습 기록에서 원본 이미지를 추출한 것입니다. 12월 4일 AI가 수행한 pySHACL 재검증과 구분하여 기록했습니다.

12월 4일 OOPS 재검사 결과는 P04 1건, P11 1건, P13 9건, P41 온톨로지 수준입니다. P08은 미검출입니다. 날짜 Shape는 정상 최소 사례 1개와 전체 일별 식단 5개에서 통과했고, 필수 날짜를 제거한 사례 1개에서 MinCount 위반 1건을 검출했습니다.

수업 도구에서는 rdfs:seeAlso로 연결된 QID 3개를 추출하여 Wikidata 라벨을 조회하고 로컬 결과와 합쳤습니다. 단일 SERVICE 질의 실행으로 표현하지 않습니다. 12월 4일의 ‘우리에 없음 6’은 로컬 비교값 미선택 상태였습니다. 12월 6일 rdfs:label을 선택해 다시 비교한 실제 화면은 같음 1, 다름 2, 위키에 없음 0, 우리에 없음 3입니다. 세 영어 라벨만 로컬에 없으며, 비교 통계는 개체 동일성이나 오류 건수가 아닙니다. [로컬 질의](report/Local-labels.rq), [비교 기록](report/federation/라벨실제비교_20261206_설명.txt)과 새 화면 두 장을 보관했습니다.

## 역할 기록

기존 업로드 자료 SW_Project_Draft1_Template-2.docx의 분담표와 대조한 역할 기록입니다. 기여율이나 별도의 작업량을 새로 산정하지 않았습니다.

- 연자함: 자료 조사와 요구사항 분석
- 조송호: 보고서 작성과 제출 관리
- 송파: 온톨로지 설계와 구현, 데이터 구축과 질의 검증, SPARQL 품질 검토와 평가

## AI 사용 기록

이 프로젝트의 코드와 관련된 모든 작업에 AI를 활용했습니다. 온톨로지 Turtle/RDF, SPARQL 질의, SHACL 규칙, Python 처리·검증 코드, HTML/CSS의 작성·수정·오류 분석에 AI의 도움을 받았습니다. 팀원은 OOPS 웹 검사와 수업 도구의 Wikidata 조회를 실행하여 화면을 보존했고, AI가 실행한 로컬 CQ·pySHACL 검증은 실행 기록으로 구분했습니다. AI 활용 사실과 실제 실행·검증 결과를 구분하여 기록했습니다.

분담의 원문 및 AI 활용 범위는 [역할 및 AI 사용 기록](report/역할_AI사용기록.txt)에 정리했습니다.

## 출처와 이용 조건

원문은 대구진천초등학교 2026년 11월 공개 식단표입니다. 게시글 주소:
https://jincheon.dge.es.kr/jincheone/na/ntt/selectNttInfo.do?mi=10089635&nttSn=41333796

기반 어휘는 FATO의 AllergenDeclaration, Allergen, concerns 및 GS1 Organization을 재사용했습니다. 전체 기반 온톨로지와 학교 원문 PDF, 강의 슬라이드와 녹음은 이 공개 패키지에 포함하지 않았습니다.

팀이 허락할 권한을 가진 자체 기여분은 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)로 제공합니다. 제3자 어휘·학교 원문·외부 CQ·화면 속 제3자 자료는 각자의 권리와 원래 조건을 따릅니다. [LICENSE](LICENSE)와 [상세 이용 조건 및 출처](report/LICENSING.txt)를 확인하십시오. 단순 사실 자체에 새 독점 권리를 주장하지 않습니다. 12월 6일 KG에 라이선스 및 범위 메타데이터를 보완했습니다. 12월 8일 라이선스 보완 후 RDF/XML로 웹 재검사했으나 P41은 계속 검출되었습니다. 선언의 존재와 도구 결과를 구분하며 원인은 추가 확인이 필요합니다. [최신 복검 기록](report/oops/OOPS_라이선스보완후_재검사_20261208.txt)과 결과 화면 두 장을 보관했습니다.

## 공개 설정

저장소: https://github.com/ririkoni/bioitda-school-meal

Pages 주소: https://ririkoni.github.io/bioitda-school-meal/

이 패키지는 Pages를 main 브랜치의 /(root)에서 발행하도록 구성했습니다. 루트의 index.html이 docs/index.html로 연결하므로 자료를 복제하지 않고 같은 사이트에서 내려받을 수 있습니다. 12월 8일 로그인하지 않은 브라우저에서 Pages와 Drive 폴더 접근을 확인했습니다. 정식 iCampus 제출 완료는 별도 확인 대상입니다.

**이 주소는 영구적이지 않다.**

2026-12-06 갱신: 사용자 동의로 자체 기여분의 CC BY 4.0를 명시하고 메타데이터 5개 트리플을 추가했습니다. KG 사실과 클래스 계층은 변경하지 않았습니다. AI가 변경 범위와 날짜 SHACL을 로컬에서 확인했습니다.

2026-12-08 갱신: 라이선스 보완 후 OOPS 웹 재검사와 화면 2장을 반영했습니다. 입력 RDF/XML은 주석 속성 선언 4개를 추가한 926개 트리플이며 제출 Turtle KG는 922개 트리플입니다. P04 1건, P11 1건, P13 9건, P41 계속 검출로 기록하며 해결 완료나 오탐 확정으로 표시하지 않습니다.

## 12월 8일 최종 보완과 제출 링크

수업 W14-2의 36:00-37:57 안내에 따라 스키마와 인스턴스를 하나의 ontology/bioitda_ext.ttl로 유지합니다. data/에 복사하지 않습니다. 39:01-40:11 안내에 따라 로컬 질의와 Wikidata 질의 원문을 각각 제출하며 단일 SERVICE 실행으로 주장하지 않습니다. [수업 안내 반영](report/수업안내_반영사항.txt)을 참고하십시오.

현재 SHACL은 날짜와 PED의 2개 Shape입니다. 최신 pySHACL 실행에서 전체 KG는 일별 기록 5개와 표시 선언 83개, 총 88개 대상에서 위반 0건입니다. 날짜 반례는 대상 1개에서 위반 1건, PED 반례는 대상 1개에서 Equals 위반 2건입니다. PED 반례 1사례의 양쪽 차집합을 각각 보고한 결과이며 잘못된 기록이 2개라는 의미는 아닙니다. [최신 검증 요약](report/validation-results/summary.json), [PED 조회](report/KR-PED-check.rq), [DCTAP](shapes/bioitda_dctap.csv)를 제공합니다. 이전 날짜 실습 캡처와 새 로컬 검증 결과를 구분했습니다.

42:33 수업 안내에 따른 iCampus URL 제출 우선 링크는 팀 Drive 폴더입니다:
https://drive.google.com/drive/folders/1-4neKMJ1orhsXA9rbjP03b0_WmVubqs2

공개 Pages 링크:
https://ririkoni.github.io/bioitda-school-meal/

[iCampus 제출 안내](report/iCampus_제출안내.txt)를 함께 제공합니다. 저장소와 Drive 업로드가 iCampus 제출 완료를 뜻하지는 않습니다.


## 12월 10일 원CQ·설계·발표 보완

- `report/CQ/원CQ_분석과_확장설계_최종.pdf`와 HTML: 최종 원CQ1·6·15·12·17의 판정, 재현 근거, 한국 신규CQ와 자료 근거, 클래스·관계 설계 선택 및 수업 개념 연결. CQ6과 CQ17은 전체 원문 의미에 대해 부분으로 제한합니다. 초기 CQ16 후보와 최종 CQ12의 차이를 명시합니다.
- `report/CQ/FATO_CQ_synthetic.ttl`과 원CQ별 `.rq`: 기존 노트북의 합성 사례를 분리하여 재현합니다. 학교 KG의 복제본이 아닙니다. 12월10일 AI 재실행 결과를 JSON/TXT로 보존합니다.
- `docs/cq-demo.html`: 공식 제출 KG를 읽어 CQ1·3·5를 실제 실행하는 발표용 브라우저 페이지. 오프라인에서는 이 HTML을 열고 같은 제출 TTL을 선택합니다. 결과를 고정한 화면이 아닙니다.
- `report/발표/`: 두 번째 발표자 중한 원고·조작, 초보자 리허설 안내, 최종 KG용 Colab 노트북. 기존 원노트북을 대체하지 않습니다.
- 브라우저 엔진은 Comunica 공식 배포본을 보존하였고 원 라이선스·출처·해시는 `docs/vendor/comunica-LICENSE.txt`에 있습니다. 엔진에는 팀 CC BY 4.0를 적용하지 않습니다. 이 보완의 코드·문서 작성과 재실행에도 AI를 활용했습니다.
- 기존 평가리포트의 12월8일 기록과 922트리플 KG는 그대로 유지합니다. 발표 페이지 추가는 새 조회 방식이며 새로운 음식 안전 판정이나 전체 OWL 추론 검증이 아닙니다.
