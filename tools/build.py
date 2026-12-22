#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""가성비 데스크 셋업 비교 가이드 — 정적 페이지 빌더.

저장소 루트에서 실행:
    python3 tools/build.py
생성 파일: index.html, links.json, sitemap.xml
"""
from html import escape
from pathlib import Path
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = "https://1987imzh-hash.github.io/"
UPDATED = "2026-12-18"
UPDATED_KO = "2026년 12월 18일"
SITE_NAME = "가성비 데스크 셋업 가이드"

# ── 알리익스프레스 제휴 (2026-12-22 한국 배송 KRW 기준) ──────────────────────
UPDATED_ALI = "2026-12-22"
UPDATED_ALI_KO = "2026년 12월 22일"
ALI_TRACKING_ID = "default"
ALI_DISCLOSURE = (
    "이 페이지에는 알리익스프레스 어필리에이트 링크가 포함되어 있으며, "
    "구매 시 일정액의 수수료를 제공받습니다."
)
USD_KRW = 1339.3  # 2026-12-22 서울 외환시장 원/달러 기준가

PAGE_TITLE = "가성비 데스크 셋업 비교 가이드 | 개발자·재택근무자 IT 주변기기 추천 (2026.12)"
PAGE_DESC = (
    "모니터·모니터암·키보드·마우스·GaN 충전기·USB-C 허브 21종을 스펙·가격대·추천 대상으로 "
    "한눈에 비교했습니다. 개발자와 재택근무자를 위한 가성비 데스크 셋업 추천 조합과 구매 "
    "체크리스트까지. 2026년 12월 시세 기준."
)
PAGE_KEYWORDS = (
    "가성비 모니터, 27인치 모니터 추천, QHD 모니터, 가성비 모니터암, 저소음 기계식 키보드, "
    "가성비 키보드, 무선 마우스 추천, GaN 충전기, 100W 충전기, USB-C 허브, 데스크 셋업, "
    "재택근무 장비, 개발자 책상, 홈오피스"
)

# ── 카테고리 ────────────────────────────────────────────────────────────────
CATS = [
    {
        "id": "monitor",
        "num": "01",
        "icon": "🖥️",
        "nav": "모니터",
        "name": "27인치 모니터",
        "heading": "27인치 모니터 가성비 비교",
        "meta": "5종 · 13만~26만 원대",
        "card_desc": "QHD 100Hz 입문부터 180Hz 게이밍·LG 사무용까지",
        "top": "monitor-v27q100",
        "desc": (
            "27인치 FHD 144Hz가 13만 원대, QHD 100Hz가 16만 원대까지 내려왔습니다. "
            "개발·문서 작업이 중심이면 글자 선명도와 화면 분할이 편한 QHD(2560×1440)를, "
            "게임도 한다면 144~180Hz를 우선하세요."
        ),
        "tips": [
            "코딩·문서·재택근무 중심이면 27인치 QHD(2560×1440)가 글자 선명도와 창 분할에서 유리합니다.",
            "스탠드 높이 조절이 없는 모델은 VESA 100×100 홀에 모니터암을 달면 높이·각도를 자유롭게 잡을 수 있습니다.",
            "게임을 겸하면 144~180Hz, 사무용은 100Hz만으로도 충분히 부드럽습니다.",
            "DP 케이블은 별매인 경우가 있으니 구성품과 HDMI·DP 단자를 함께 확인하세요.",
        ],
    },
    {
        "id": "arm",
        "num": "02",
        "icon": "🦾",
        "nav": "모니터암",
        "name": "모니터암",
        "heading": "가성비 모니터암 비교",
        "meta": "3종 · 2.7만~3.7만 원",
        "card_desc": "2만 원대 가스스프링부터 32인치 고중량까지",
        "top": "arm-nb-f80",
        "desc": (
            "모니터암은 책상 위에서 가장 적은 돈으로 체감 변화가 큰 장비입니다. 27인치 이하 "
            "가벼운 모니터는 2~3만 원대 가스스프링으로 충분하고, 32인치나 무거운 게이밍 "
            "모니터는 고중량 모델을 고르세요."
        ),
        "tips": [
            "스탠드를 뺀 모니터 본체 무게보다 허용 하중이 2~3kg 넉넉해야 처지지 않습니다.",
            "27인치 이하·7kg 이하는 2~3만 원대(노스바유 F80, 카멜 CA1)로도 충분합니다.",
            "32인치 이상이거나 무거운 게이밍 모니터는 고중량형(카멜 CA1H, 2~12kg)을 고르세요.",
            "책상 상판 두께(클램프 10~90mm)와 VESA 75×75·100×100 지원 여부를 먼저 확인하세요.",
        ],
    },
    {
        "id": "keyboard",
        "num": "03",
        "icon": "⌨️",
        "nav": "키보드",
        "name": "키보드",
        "heading": "가성비 키보드 비교 (저소음·기계식)",
        "meta": "4종 · 4만~9만 원대",
        "card_desc": "저소음 기계식부터 LCD·노브 커스텀까지",
        "top": "kb-aula-f87pro",
        "desc": (
            "5만 원대에도 가스켓 마운트·핫스왑·3모드 무선을 갖춘 기계식 키보드가 많습니다. "
            "사무실이나 밤 시간 재택이라면 저소음 스위치(바다·피치·선셋 등) 옵션을 고르는 "
            "것이 핵심입니다."
        ),
        "tips": [
            "조용한 환경에서는 저소음 스위치(바다·피치·선셋 등)와 흡음 구조를 갖춘 모델을 고르세요.",
            "숫자 입력이 많은 코딩·회계 업무는 텐키리스보다 96%·풀배열이 편합니다.",
            "핫스왑 지원 모델은 나중에 스위치만 사서 바꿔 끼워 키감과 소음을 바꿀 수 있습니다.",
            "유선·2.4GHz·블루투스 3모드를 지원하면 데스크톱과 노트북을 함께 쓰기 좋습니다.",
        ],
    },
    {
        "id": "mouse",
        "num": "04",
        "icon": "🖱️",
        "nav": "마우스",
        "name": "무선 마우스",
        "heading": "가성비 무선 마우스 비교",
        "meta": "3종 · 3만~13만 원대",
        "card_desc": "3만 원대 게이밍부터 무소음 사무용 플래그십까지",
        "top": "mouse-logitech-g304",
        "desc": (
            "무선 마우스는 3만 원대 게이밍 모델과 12만 원대 사무용 플래그십 사이에서 고르면 "
            "됩니다. 하루 8시간 이상 클릭하는 분이라면 저소음 클릭과 가로휠이 있는 모델이 "
            "손목과 소음 모두 편합니다."
        ),
        "tips": [
            "장시간 사무용은 저소음 클릭·가로휠·멀티페어링을 갖춘 MX Master 3S가 사실상 표준입니다.",
            "게임과 가성비를 함께 챙기려면 1ms 무선(2.4GHz)과 99g 경량의 G304가 무난합니다.",
            "AA 건전지형은 배터리 걱정이 없고, 내장 충전식은 케이블 없이 깔끔합니다.",
            "데스크톱은 전용 동글, 노트북은 블루투스를 함께 지원하는 제품이 편합니다.",
        ],
    },
    {
        "id": "charger",
        "num": "05",
        "icon": "🔌",
        "nav": "충전기",
        "name": "GaN 멀티충전기",
        "heading": "GaN 멀티충전기 비교 (65W·100W)",
        "meta": "3종 · 2.6만~6.1만 원",
        "card_desc": "2.5만 원대 65W부터 노트북용 100W 3포트까지",
        "top": "charger-baseus-gan5-100w",
        "desc": (
            "GaN 충전기는 작고 발열이 적어 책상 위 멀티탭을 정리하기 좋습니다. "
            "폰·태블릿·맥북 에어는 65W로 충분하고, 14~16인치 노트북을 쓰거나 동시 충전이 "
            "잦다면 100W 이상을 고르세요."
        ),
        "tips": [
            "노트북을 충전하려면 단일 USB-C 포트 출력이 65W 이상인지 확인하세요.",
            "여러 포트를 동시에 쓰면 출력이 나뉩니다. 100W 단일 출력이 필요하면 C 포트 하나만 꽂아 쓰세요.",
            "PD·PPS를 모두 지원하면 아이폰과 갤럭시 고속충전을 함께 챙길 수 있습니다.",
            "고출력 충전기에는 100W·240W 표기가 있는 USB-C 케이블을 함께 쓰세요.",
        ],
    },
    {
        "id": "hub",
        "num": "06",
        "icon": "🔗",
        "nav": "허브",
        "name": "USB-C 허브",
        "heading": "USB-C 허브 비교 (노트북 도킹)",
        "meta": "3종 · 3.9만~5.4만 원",
        "card_desc": "4K 60Hz HDMI·PD 100W 충전 패스스루 기본",
        "top": "hub-ugreen-u35999",
        "desc": (
            "노트북 한 대로 모니터·SD카드·유선랜·충전까지 연결하려면 USB-C 허브가 "
            "필수입니다. HDMI가 4K 60Hz인지, 노트북 충전 패스스루가 85~100W인지 두 가지를 "
            "먼저 확인하세요."
        ),
        "tips": [
            "모니터 출력은 HDMI 2.0(4K@60Hz) 이상인지 확인하세요. 4K 30Hz 제품은 커서가 눈에 띄게 끊깁니다.",
            "노트북 충전 패스스루(PD 85~100W)를 지원해야 허브를 꽂은 채로 충전할 수 있습니다.",
            "외장 SSD를 쓴다면 USB 3.2 10Gbps 포트가 있는지, 5Gbps인지 확인하세요.",
            "SD카드·유선 이어폰·랜 포트가 필요하면 7in1·9in1 구성을 고르세요.",
        ],
    },
]

# ── 제품 카탈로그 (2026-12-18 온라인 시세 기준) ─────────────────────────────
PRODUCTS = [
    # ── 27인치 모니터 ──
    {
        "id": "monitor-v27q100",
        "cat": "monitor",
        "name": "주연테크 V27Q100",
        "badge": "가성비 QHD",
        "tagline": "20만 원 아래 QHD 100Hz 입문",
        "specs": "27형 QHD(2560×1440) · IPS · 100Hz · 밝기 300nit · sRGB 100% · FreeSync/G-Sync 호환 · VESA 100×100 · 틸트 스탠드(높이 조절 X)",
        "price_text": "약 16만 5천 원",
        "price": 164500,
        "fit": "QHD를 처음 쓰는 사무·입문",
        "query": "주연테크 V27Q100",
    },
    {
        "id": "monitor-q27b36",
        "cat": "monitor",
        "name": "알파스캔 AOC Q27B36",
        "badge": "사무·작업 균형",
        "tagline": "QHD IPS 100Hz, 350nit 보더리스",
        "specs": "27형 QHD · IPS · 100Hz · 밝기 350nit · 응답 1ms · 보더리스 · 무결점 모델 운영",
        "price_text": "약 24만 원대",
        "price": 240000,
        "fit": "문서·코딩·가벼운 디자인",
        "query": "알파스캔 AOC Q27B36",
    },
    {
        "id": "monitor-q27q50gn",
        "cat": "monitor",
        "name": "알파스캔 콘퀘스트 27Q50GN",
        "badge": "180Hz 게이밍",
        "tagline": "QHD 180Hz IPS·HDR10·스피커 내장",
        "specs": "27형 QHD · IPS · 180Hz · 1ms(MPRT) · 400nit · HDR10 · sRGB 130% · 스피커 내장 · FreeSync/G-Sync 호환 · VESA 100×100",
        "price_text": "259,000원",
        "price": 259000,
        "fit": "게임도 하는 QHD 원픽",
        "query": "알파스캔 콘퀘스트 27Q50GN",
    },
    {
        "id": "monitor-tfg27f14p2",
        "cat": "monitor",
        "name": "한성컴퓨터 TFG27F14P2",
        "badge": "10만 원대 입문",
        "tagline": "FHD IPS 144Hz를 가장 저렴하게",
        "specs": "27형 FHD(1920×1080) · IPS · 144Hz · 1ms · 밝기 350nit",
        "price_text": "약 13만 원대",
        "price": 130000,
        "fit": "예산 우선·입문 게이밍",
        "query": "한성컴퓨터 TFG27F14P2",
    },
    {
        "id": "monitor-27ms500",
        "cat": "monitor",
        "name": "LG전자 27MS500",
        "badge": "브랜드 스테디셀러",
        "tagline": "LG 마감·AS로 고르는 사무용 FHD",
        "specs": "27형 FHD · IPS · 100Hz · 5ms(GTG) · 밝기 250nit · HDMI · 틸트 · 3.5kg",
        "price_text": "약 18만 원",
        "price": 181090,
        "fit": "브랜드 신뢰·사무용",
        "query": "LG전자 27MS500",
    },
    # ── 모니터암 ──
    {
        "id": "arm-nb-f80",
        "cat": "arm",
        "name": "노스바유 NB F80",
        "badge": "국민 모니터암",
        "tagline": "2만 원대 가스스프링 표준",
        "specs": "싱글 가스스프링 · 17~30형 · 최대 9kg · VESA 75×75/100×100 · 클램프 20~90mm(그로밋 겸용) · 틸트/스위블/피벗 · 케이블 정리",
        "price_text": "약 2만 7천~2만 9천 원",
        "price": 27000,
        "fit": "27인치 이하 가벼운 모니터",
        "query": "노스바유 NB F80 모니터암",
    },
    {
        "id": "arm-camel-ca1",
        "cat": "arm",
        "name": "카멜마운트 CA1",
        "badge": "국내 A/S",
        "tagline": "27인치 이하·6.5kg까지 실속형",
        "specs": "싱글 클램프 · 최대 27~32형(공식 허용 6.5kg) · VESA 75×75/100×100 · 클램프 10~85mm · 피벗 360° · 암 길이 480mm · 블랙",
        "price_text": "약 2만 8천~2만 9천 원",
        "price": 28000,
        "fit": "부품·A/S를 챙기는 실속파",
        "query": "카멜마운트 CA1 모니터암",
    },
    {
        "id": "arm-camel-ca1h",
        "cat": "arm",
        "name": "카멜마운트 CA1H",
        "badge": "고중량",
        "tagline": "32인치·무거운 모니터도 거뜬",
        "specs": "고중량 싱글 · 최대 40형 · 2~12kg · VESA 75×75/100×100 · 클램프 10~80mm · 틸트/스위블/피벗",
        "price_text": "36,450원",
        "price": 36450,
        "fit": "32인치·게이밍 모니터",
        "query": "카멜마운트 CA1H 모니터암",
    },
    # ── 키보드 ──
    {
        "id": "kb-aula-f75",
        "cat": "keyboard",
        "name": "AULA F75 독거미",
        "badge": "감성·타건",
        "tagline": "가스켓 풀윤활 75% 무선",
        "specs": "75% 80키 · 가스켓 마운트 · 풀윤활 · 3모드(유선/2.4GHz/Bluetooth 5.0) · 핫스왑 · PBT 키캡 · 볼륨 노브 · RGB · 약 1,023g",
        "price_text": "약 5만~7만 9천 원(축·구성별)",
        "price": 50000,
        "fit": "책상 공간 아끼고 타건감 원할 때",
        "query": "AULA F75 독거미 키보드",
    },
    {
        "id": "kb-aula-f87pro",
        "cat": "keyboard",
        "name": "AULA F87 Pro (저소음)",
        "badge": "저소음 입문",
        "tagline": "조용한 사무실용 저소음 바다·피치축 옵션",
        "specs": "텐키리스 87키 · 가스켓+5중 흡음 · 3모드 · 핫스왑 · PBT · 저소음 바다축/피치축 선택 가능 · 4,000mAh",
        "price_text": "약 4만~5만 원대",
        "price": 45000,
        "fit": "재택·사무실 저소음 입문",
        "query": "AULA F87 Pro 저소음 키보드",
    },
    {
        "id": "kb-flowerflow-ak47",
        "cat": "keyboard",
        "name": "프리플로우 Archon AK47 / AK74",
        "badge": "코딩·풀배열",
        "tagline": "LCD·노브·8000mAh 커스텀 입문",
        "specs": "AK47 텐키리스 87키 / AK74 풀배열 · 3모드 · 8000mAh · 핫스왑 · 5중 흡음 · LCD 디스플레이·노브 · 저소음 피치축 옵션",
        "price_text": "5만 9,900원~(TKL) · 7만 4천 원~(풀배열)",
        "price": 59900,
        "fit": "숫자 입력 많은 코딩·문서 작업",
        "query": "프리플로우 아콘 AK74 키보드",
    },
    {
        "id": "kb-gkg108r",
        "cat": "keyboard",
        "name": "주연테크 긱스타 GKG108R",
        "badge": "맥·윈 저소음",
        "tagline": "HMX 선셋 저소음축 풀배열",
        "specs": "108키 풀배열 · 저소음 HMX 선셋축(옵션: 몽돌 화이트) · 유선+2.4GHz+블루투스 · 6,000mAh · 5층 흡음 구조 · 핫스왑 · 맥OS 모드 지원",
        "price_text": "94,000원",
        "price": 94000,
        "fit": "맥북·윈도우 병행, 조용한 풀배열",
        "query": "주연테크 긱스타 GKG108R",
    },
    # ── 마우스 ──
    {
        "id": "mouse-logitech-g304",
        "cat": "mouse",
        "name": "로지텍 G304 LIGHTSPEED",
        "badge": "가성비 무선",
        "tagline": "3만 원대 1ms 무선 게이밍",
        "specs": "2.4GHz LIGHTSPEED · HERO 센서 12,000DPI · AA 1개(최대 250시간) · 99g · 116×62×38mm · 5버튼 · 2년 보증",
        "price_text": "약 3만~3만 3천 원",
        "price": 30400,
        "fit": "가성비 게이밍·서브 마우스",
        "query": "로지텍 G304 무선 마우스",
    },
    {
        "id": "mouse-logitech-m650",
        "cat": "mouse",
        "name": "로지텍 시그니처 M650",
        "badge": "조용한 사무용",
        "tagline": "무소음 클릭 + 블루투스 멀티",
        "specs": "블루투스/Logi Bolt/동글 · 4,000DPI · 저소음 클릭 · AA 1개 · 101g · 107×62×38mm · 5버튼 · Logi Options+",
        "price_text": "약 3만 5천~4만 6천 원",
        "price": 34900,
        "fit": "사무실·도서관 조용한 클릭",
        "query": "로지텍 시그니처 M650 무선 마우스",
    },
    {
        "id": "mouse-mx-master-3s",
        "cat": "mouse",
        "name": "로지텍 MX Master 3S",
        "badge": "장시간 작업",
        "tagline": "가로휠·무한휠·저소음 클릭의 끝판왕",
        "specs": "다크필드 8,000DPI · 무한휠+가로휠 · 저소음 클릭 · 블루투스/Logi Bolt(최대 3대 페어링) · USB-C 충전(최대 70일) · 141g",
        "price_text": "약 11만 9천~13만 4천 원",
        "price": 119000,
        "fit": "하루 8시간 이상 코딩·엑셀",
        "query": "로지텍 MX Master 3S",
    },
    # ── 충전기 ──
    {
        "id": "charger-sinji-65w",
        "cat": "charger",
        "name": "신지모루 O PD GaN 65W",
        "badge": "가정용 가성비",
        "tagline": "2.5만 원대 접지형 3포트 65W",
        "specs": "USB-C×2 + USB-A×1 · 단일 C 최대 65W · PD 3.0/PPS/QC 3.0 · 접지형 · 과전류·과압 보호",
        "price_text": "25,900원",
        "price": 25900,
        "fit": "폰+태블릿, 가벼운 노트북",
        "query": "신지모루 O PD GaN 65W 충전기",
    },
    {
        "id": "charger-baseus-gan5-100w",
        "cat": "charger",
        "name": "베이스어스 GaN5 Pro 100W",
        "badge": "노트북까지",
        "tagline": "3만 원 아래 100W 3포트",
        "specs": "USB-C×2 + USB-A×1 · 단일 C 최대 100W · PD 3.0/PPS/QC 4.0+ · GaN5 칩셋 · 9중 보호 회로 · 케이블 별매",
        "price_text": "약 29,500원",
        "price": 29500,
        "fit": "노트북+폰 동시 충전",
        "query": "베이스어스 GaN5 Pro 100W 충전기",
    },
    {
        "id": "charger-ugreen-nexode-100w",
        "cat": "charger",
        "name": "UGREEN 넥소드 프로 100W 3포트",
        "badge": "브랜드 안정",
        "tagline": "PD 3.1·PPS, 193g 컴팩트",
        "specs": "USB-C×2 + USB-A×1 · 단일 C 최대 100W · PD 3.1/PPS/QC 4+ · GaN · 193g · 71×43×33mm",
        "price_text": "약 60,900원",
        "price": 60900,
        "fit": "안정성·휴대성 모두 챙길 때",
        "query": "UGREEN 넥소드 프로 100W 3포트 충전기",
    },
    # ── USB-C 허브 ──
    {
        "id": "hub-ugreen-u35999",
        "cat": "hub",
        "name": "UGREEN U-35999 6in1",
        "badge": "10Gbps 가성비",
        "tagline": "4만 원 이하 USB 3.2 10Gbps 6포트",
        "specs": "USB-C×2(10Gbps) + USB-A×2 · HDMI 4K@60Hz · PD 100W 패스스루 · 무전원/유전원 겸용 · 2025년 3월 등록 모델",
        "price_text": "39,900원",
        "price": 39900,
        "fit": "외장 SSD·4K 모니터 함께",
        "query": "유그린 U-35999 6in1 허브",
    },
    {
        "id": "hub-belkin-avc022",
        "cat": "hub",
        "name": "벨킨 Connect 5in1 (AVC022)",
        "badge": "노트북 필수",
        "tagline": "HDMI 4K60 + PD 100W 5in1",
        "specs": "USB-A×3(5Gbps/USB 2.0) + USB-C · HDMI 2.0 4K@60Hz · PD 100W(호스트 충전) · 케이블 일체형 0.2m · 2년 A/S",
        "price_text": "38,900원",
        "price": 38900,
        "fit": "노트북 거치 데스크 기본기",
        "query": "벨킨 AVC022 5in1 허브",
    },
    {
        "id": "hub-belkin-avc009",
        "cat": "hub",
        "name": "벨킨 7in1 (AVC009fq)",
        "badge": "SD·이어폰까지",
        "tagline": "SD/microSD·3.5mm 포함 7포트",
        "specs": "USB-A×2(5Gbps) · HDMI 2.0 4K@60Hz · SD/microSD 리더 · 3.5mm 오디오 · PD 100W · 케이블 일체형 · 2년 A/S",
        "price_text": "약 5만 4천 원",
        "price": 54400,
        "fit": "카메라 SD카드·유선 이어폰 쓰는 분",
        "query": "벨킨 AVC009 7in1 허브",
    },
]

# ── 알리익스프레스 직구 가성비 픽 (2026-12-22 한국 배송 KRW 기준, 포털 링크 생성) ──
ALI_PRODUCTS = [
    {
        "id": "ali-monitor-lightbar",
        "cat": "모니터 조명",
        "name": "홈피쉬 50cm 모니터 라이트 바",
        "badge": "8K+ 판매",
        "tagline": "모니터에 걸어 쓰는 USB 라이트 바",
        "specs": "50cm · USB 전원 · 무단계 밝기 조절 · 색온도 4~5단계 · 60분 타이머 · 블랙/화이트",
        "price_text": "약 ₩10,100",
        "usd_text": "≈ $7.5",
        "meta": "★ 4.9 · 리뷰 1,047",
        "fit": "모니터 위 보조 조명이 필요한 재택·개발",
        "product_url": "https://www.aliexpress.com/item/1005007805766024.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c3sDkIQA",
    },
    {
        "id": "ali-laptop-stand",
        "cat": "노트북 거치대",
        "name": "알루미늄 접이식 노트북 스탠드",
        "badge": "20K+ 판매",
        "tagline": "접어서 들고 다니는 알루미늄 노트북·태블릿 거치대",
        "specs": "알루미늄 합금 · 각도 조절 접이식 · 8~16인치 노트북·태블릿 · 열 방출 홀 · 그레이/실버",
        "price_text": "약 ₩4,310 (신규 회원 전용 혜택가 ₩1,503)",
        "usd_text": "≈ $3.2",
        "meta": "★ 4.9 · 리뷰 2,326",
        "fit": "노트북을 눈높이로 올려 목·거북목 부담 줄이기",
        "product_url": "https://www.aliexpress.com/item/1005008932937285.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c3nzNq5U",
    },
    {
        "id": "ali-desk-mat",
        "cat": "데스크 매트",
        "name": "대형 PU 가죽 데스크 매트",
        "badge": "10K+ 판매",
        "tagline": "책상 전체를 덮는 방수 PU 가죽 매트",
        "specs": "60×35 / 80×40 / 90×43 / 100×50 / 120×50cm · 30가지 색상 · 미끄럼 방지 · 오염 닦기 쉬운 PU",
        "price_text": "약 ₩1,503 (신규 회원 전용 혜택가 · 원가 ₩4,543)",
        "usd_text": "≈ $1.1",
        "meta": "★ 4.7 · 리뷰 1,788",
        "fit": "책상 보호 + 키보드·마우스 패드 겸용",
        "product_url": "https://www.aliexpress.com/item/1005007082286046.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c4mrysuK",
    },
    {
        "id": "ali-wrist-rest",
        "cat": "손목 받침대",
        "name": "천사 날개 메모리폼 손목 받침대 세트",
        "badge": "9K+ 판매",
        "tagline": "키보드·마우스용 메모리폼 손목 받침대",
        "specs": "메모리폼 · 키보드/마우스 세트 · 롱/숏 선택 · 12가지 색상 · 미끄럼 방지 바닥",
        "price_text": "약 ₩1,503 (신규 회원 전용 혜택가 · 원가 ₩4,276)",
        "usd_text": "≈ $1.1",
        "meta": "★ 4.9 · 리뷰 1,224",
        "fit": "장시간 타이핑할 때 손목 부담 줄이기",
        "product_url": "https://www.aliexpress.com/item/1005007573036416.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c4BLW602",
    },
    {
        "id": "ali-baseus-cable",
        "cat": "USB-C 케이블",
        "name": "Baseus 100W USB-C to USB-C 케이블",
        "badge": "100K+ 판매",
        "tagline": "100W/5A PD 고속충전 C to C 케이블",
        "specs": "100W/5A PD · 60W 옵션 · 1m/2m · 그레이·레드 · 100W 충전기·노트북과 호환",
        "price_text": "약 ₩1,503 (원가 ₩4,593)",
        "usd_text": "≈ $1.1",
        "meta": "★ 4.9 · 리뷰 10,944",
        "fit": "노트북·아이폰·갤럭시 고속충전",
        "product_url": "https://www.aliexpress.com/item/1005005912594648.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c2zbRToq",
    },
    {
        "id": "ali-ugreen-hub",
        "cat": "USB-C 허브",
        "name": "UGREEN Uno USB-C 허브",
        "badge": "7K+ 판매",
        "tagline": "4K60Hz HDMI·PD 100W·USB 3.2 10Gbps 도킹 허브",
        "specs": "5-in-1 5Gbps / 6-in-1 10Gbps / 7-in-1 5Gbps RJ45 / 8-in-1 10Gbps SDTF · HDMI 2.0 4K@60Hz · PD 100W 패스스루 · USB 3.2 Gen2 최대 10Gbps",
        "price_text": "약 ₩26,674 (5-in-1 기준 · 원가 ₩52,507)",
        "usd_text": "≈ $19.9",
        "meta": "★ 4.8 · 리뷰 1,231",
        "fit": "노트북 도킹·모니터 연결",
        "product_url": "https://www.aliexpress.com/item/1005007398525395.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c2xLF6k2",
    },
    {
        "id": "ali-cable-tidy",
        "cat": "케이블 정리",
        "name": "케이블 정리 와이어 테이프 (1M/5M)",
        "badge": "100K+ 판매",
        "tagline": "감아서 자르는 케이블 정리·보호 테이프",
        "specs": "1M / 3M / 5M · 블랙·그레이 · 감아서 원하는 길이로 절단 · 충전선·이어폰·마우스선 정리",
        "price_text": "약 ₩1,503 (신규 회원 전용 혜택가 · 원가 ₩3,604)",
        "usd_text": "≈ $1.1",
        "meta": "★ 4.9 · 리뷰 13,955",
        "fit": "책상 위 케이블 정리",
        "product_url": "https://www.aliexpress.com/item/1005007097094437.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c4kzSmIm",
    },
    {
        "id": "ali-kbdiy-keycaps",
        "cat": "키캡",
        "name": "KBDiy GMK 스타일 PBT 키캡",
        "badge": "1K+ 판매",
        "tagline": "체리 프로필 더블샷 PBT 키캡",
        "specs": "PBT 더블샷 · 체리 프로필 · GMK BOW·WOB·Olivia·Red Samurai 등 · Aula F75/F87 Pro·GMK67·GK61 등 호환 (리뷰 171개 중 14개가 몰드·폰트 편차 언급)",
        "price_text": "약 ₩18,992 (신규 회원 전용 혜택가 · 원가 ₩27,033)",
        "usd_text": "≈ $14.2",
        "meta": "★ 4.7 · 리뷰 171",
        "fit": "60~100% 배열 기계식 키보드 꾸미기",
        "product_url": "https://www.aliexpress.com/item/1005005484468911.html",
        "affiliate_url": "https://s.click.aliexpress.com/e/_c3OssaNk",
    },
]

# ── 상황별 추천 조합 ────────────────────────────────────────────────────────
PICKS = [
    {
        "title": "10만 원대 입문 셋업 (모니터 제외)",
        "who": "쓰던 모니터는 그대로 두고 책상 높이·타건·마우스부터 바꾸고 싶은 분",
        "items": [
            ("arm-nb-f80", "모니터암"),
            ("kb-aula-f87pro", "키보드"),
            ("mouse-logitech-g304", "마우스"),
        ],
        "note": "세 가지만 바꿔도 목·손목·소음 스트레스가 확 줄어듭니다. 모니터까지 바꾼다면 20만 원대 조합을 보세요.",
    },
    {
        "title": "20만 원대 모니터 포함 입문 셋업",
        "who": "첫 책상 셋업을 20만 원대로 끝내고 싶은 분",
        "items": [
            ("monitor-tfg27f14p2", "모니터"),
            ("arm-nb-f80", "모니터암"),
            ("kb-aula-f87pro", "키보드"),
            ("mouse-logitech-g304", "마우스"),
        ],
        "note": "FHD 144Hz IPS 모니터를 넣고도 23만 원 안팎입니다. QHD가 필요하면 주연테크 V27Q100으로 바꿔 3만 5천 원 정도만 더 내면 됩니다.",
    },
    {
        "title": "장시간 코딩·문서 작업용",
        "who": "하루 8시간 이상 앉아 개발·문서 작업을 하는 분",
        "items": [
            ("monitor-v27q100", "모니터"),
            ("arm-camel-ca1h", "모니터암"),
            ("kb-gkg108r", "키보드"),
            ("mouse-mx-master-3s", "마우스"),
            ("charger-ugreen-nexode-100w", "충전기"),
            ("hub-belkin-avc009", "허브"),
        ],
        "note": "QHD 모니터에 저소음 풀배열 키보드, 무한휠 마우스, SD카드 포함 허브까지 갖춘 실사용 중심 조합입니다.",
    },
    {
        "title": "재택·사무실 저소음 셋업",
        "who": "화상회의·전화가 많고 주변 소음을 신경 쓰는 분",
        "items": [
            ("monitor-27ms500", "모니터"),
            ("arm-nb-f80", "모니터암"),
            ("kb-aula-f87pro", "키보드"),
            ("mouse-logitech-m650", "마우스"),
            ("charger-sinji-65w", "충전기"),
        ],
        "note": "저소음 바다축 키보드와 무소음 클릭 마우스, LG 모니터로 맞춘 조용한 사무용 조합입니다.",
    },
    {
        "title": "노트북 원커넥션 데스크",
        "who": "노트북 한 대를 모니터·키보드·마우스에 꽂아 쓰는 분",
        "items": [
            ("hub-ugreen-u35999", "허브"),
            ("charger-sinji-65w", "충전기"),
            ("monitor-v27q100", "모니터"),
            ("arm-nb-f80", "모니터암"),
            ("kb-aula-f87pro", "키보드"),
            ("mouse-logitech-m650", "마우스"),
        ],
        "note": "허브와 충전기로 케이블을 모니터 뒤에 숨기고, 노트북은 필요할 때만 꽂아 쓰는 구성입니다.",
    },
    {
        "title": "게임도 겸하는 QHD 180Hz 셋업",
        "who": "퇴근 후 게임과 업무를 같은 책상에서 해결하는 분",
        "items": [
            ("monitor-q27q50gn", "모니터"),
            ("arm-camel-ca1h", "모니터암"),
            ("kb-aula-f75", "키보드"),
            ("mouse-logitech-g304", "마우스"),
            ("charger-baseus-gan5-100w", "충전기"),
        ],
        "note": "QHD 180Hz IPS 모니터와 가스켓 75% 키보드, 1ms 무선 마우스로 게이밍과 작업을 모두 커버합니다.",
    },
]

# ── FAQ ────────────────────────────────────────────────────────────────────
FAQS = [
    (
        "가성비 모니터암은 2만 원대와 10만 원대가 뭐가 다른가요?",
        [
            "27인치 이하·7kg 이하 평면 모니터라면 2~3만 원대 가스스프링(노스바유 F80, 카멜 CA1)으로도 처짐 없이 몇 년 쓰는 경우가 많습니다. 차이는 조작감, 마감, 장력이 오래 유지되는 정도, A/S에서 갈립니다.",
            "무거운 32인치·커브드 모니터이거나 모니터를 하루에도 여러 번 당기고 미는 분이라면 고중량형(카멜 CA1H)이나 10만 원대 상위 모델이 낫습니다.",
        ],
    ),
    (
        "조용한 사무실에서 기계식 키보드를 써도 될까요?",
        [
            "가능합니다. 저소음 스위치(바다·피치·선셋 등)와 흡음 구조를 갖춘 모델을 고르세요. AULA F87 Pro(저소음 바다축), 주연테크 긱스타 GKG108R(HMX 선셋축), 프리플로우 아콘 AK 시리즈(저소음 피치축)가 대표적입니다.",
            "핫스왑을 지원하는 제품은 나중에 저소음 스위치만 따로 사서 바꿔 끼워도 됩니다.",
        ],
    ),
    (
        "GaN 충전기 65W와 100W 중 뭘 골라야 하나요?",
        [
            "스마트폰·태블릿·맥북 에어 정도면 65W로 충분하고, 14~16인치 노트북을 쓰거나 노트북과 폰을 동시에 충전하려면 100W 이상을 권합니다.",
            "단일 USB-C 포트 출력이 기기 요구 전력을 넘는지 확인하고, 여러 포트를 동시에 쓰면 출력이 나뉜다는 점도 기억하세요.",
        ],
    ),
    (
        "USB-C 허브에서 4K 60Hz와 4K 30Hz 차이가 큰가요?",
        [
            "큽니다. 4K 30Hz는 마우스 커서와 스크롤이 눈에 띄게 끊겨 작업용으로 불편합니다. HDMI 2.0 이상(4K@60Hz)을 지원하는지, 노트북 충전 패스스루가 85~100W인지 두 가지를 먼저 보세요.",
            "외장 SSD를 쓴다면 USB 3.2 10Gbps 포트가 있는지도 함께 확인하면 좋습니다.",
        ],
    ),
    (
        "가격은 어디서 봤고, 얼마나 자주 바뀌나요?",
        [
            "2026년 12월 18일 기준 다나와·쿠팡·컴퓨존 등 온라인 판매가를 참고한 대략치입니다. IT 주변기기는 행사·쿠폰·색상·축(구성)에 따라 수시로 바뀝니다.",
            "구매 전 각 제품의 '쿠팡에서 가격 확인하기' 버튼으로 최종 가격과 옵션을 확인하세요.",
        ],
    ),
]

PRODUCT_BY_ID = {p["id"]: p for p in PRODUCTS}
CAT_BY_ID = {c["id"]: c for c in CATS}


def e(text: str) -> str:
    return escape(text, quote=True)


def coupang_search(query: str) -> str:
    return "https://www.coupang.com/np/search?q=" + quote(query)


def fmt_won_man(total: int) -> str:
    man = int(total / 10000 + 0.5)
    return f"약 {man}만 원"


def json_ld() -> str:
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": SITE_URL + "#website",
                "name": SITE_NAME,
                "url": SITE_URL,
                "description": PAGE_DESC,
                "inLanguage": "ko-KR",
            },
            {
                "@type": "ItemList",
                "name": "가성비 데스크 셋업 제품 21종",
                "numberOfItems": len(PRODUCTS),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i,
                        "item": {
                            "@type": "Product",
                            "name": p["name"],
                            "description": p["tagline"] + " — " + p["specs"],
                            "category": CAT_BY_ID[p["cat"]]["name"],
                            "url": SITE_URL + "#" + p["id"],
                        },
                    }
                    for i, p in enumerate(PRODUCTS, start=1)
                ],
            },
            {
                "@type": "ItemList",
                "name": f"알리익스프레스 직구 가성비 {len(ALI_PRODUCTS)}종",
                "numberOfItems": len(ALI_PRODUCTS),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i,
                        "item": {
                            "@type": "Product",
                            "name": p["name"],
                            "description": p["tagline"] + " — " + p["specs"],
                            "category": p["cat"],
                            "url": p["product_url"],
                        },
                    }
                    for i, p in enumerate(ALI_PRODUCTS, start=1)
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": " ".join(answers),
                        },
                    }
                    for q, answers in FAQS
                ],
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2)


FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%231d4ed8'/%3E"
    "%3Crect x='12' y='14' width='40' height='26' rx='4' fill='%23ffffff'/%3E"
    "%3Crect x='20' y='44' width='24' height='4' rx='2' fill='%23ffffff'/%3E"
    "%3C/svg%3E"
)


def render_header() -> str:
    nav_items = [('<a href="#picks">상황별 추천</a>')] + [
        f'<a href="#{c["id"]}">{e(c["nav"])}</a>' for c in CATS
    ] + ['<a href="#ali">알리 직구</a>', '<a href="#faq">FAQ</a>']
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top" aria-label="{e(SITE_NAME)} 홈">
      <span class="brand-mark" aria-hidden="true">🖥️</span>
      <span class="brand-text"><strong>데스크 셋업 가이드</strong><small>가성비 IT·주변기기 비교</small></span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
      {' '.join(nav_items)}
    </nav>
  </div>
</header>
<div class="disclosure" role="note">
  <div class="wrap"><strong>쿠팡 파트너스 고지</strong> · 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</div>
</div>
<div class="disclosure ali-disclosure-bar" role="note">
  <div class="wrap"><strong>알리익스프레스 제휴 고지</strong> · {e(ALI_DISCLOSURE)}</div>
</div>"""


def render_hero() -> str:
    return f"""<section class="hero" id="top" aria-labelledby="hero-title">
  <div class="wrap">
    <p class="eyebrow">2026년 12월 시세 기준 · IT·데스크 주변기기 {len(PRODUCTS)}종 비교</p>
    <h1 id="hero-title">개발자·재택근무자를 위한<br>가성비 데스크 셋업 비교 가이드</h1>
    <p class="lead">하루 8시간 앉아 일하는 책상을 기준으로 모니터부터 모니터암·키보드·마우스·충전기·USB-C 허브까지 스펙을 나란히 놓고 비교했습니다. 가격은 온라인 최저가 시세를 기준으로 정리했고, 예산별 추천 조합과 구매 전 체크리스트도 함께 담았습니다.</p>
    <ul class="hero-meta">
      <li><b>{len(CATS)}</b>개 카테고리</li>
      <li><b>{len(PRODUCTS)}</b>개 제품</li>
      <li>가격 시세 <b>{UPDATED}</b> 확인</li>
      <li>구매 버튼은 쿠팡·알리로 연결</li>
      <li>알리 직구 픽 <b>{len(ALI_PRODUCTS)}</b>종</li>
    </ul>
  </div>
</section>"""


def render_categories() -> str:
    cards = []
    for c in CATS:
        top = PRODUCT_BY_ID[c["top"]]
        cards.append(
            f"""      <a class="cat-card" href="#{c['id']}">
        <span class="cat-icon" aria-hidden="true">{c['icon']}</span>
        <h3>{e(c['name'])}</h3>
        <span class="cat-meta">{e(c['meta'])}</span>
        <p>{e(c['card_desc'])}</p>
        <span class="cat-pick">대표 픽 · <b>{e(top['name'])}</b></span>
      </a>"""
        )
    return f"""<section class="section" id="categories" aria-labelledby="categories-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="categories-title">카테고리 한눈에 보기</h2>
      <p>책상 한 곳을 바꾸는 순서는 보통 모니터암 → 키보드·마우스 → 모니터 → 충전기·허브 순입니다. 카테고리 카드를 누르면 바로 비교표로 이동합니다.</p>
    </div>
    <div class="cat-grid">
{chr(10).join(cards)}
    </div>
  </div>
</section>"""


def render_picks() -> str:
    cards = []
    for pick in PICKS:
        items_html = []
        total = 0
        for pid, role in pick["items"]:
            p = PRODUCT_BY_ID[pid]
            total += p["price"]
            items_html.append(
                f"""          <li>
            <span><span class="pick-role">{e(role)}</span><a href="#{p['id']}">{e(p['name'])}</a></span>
            <span class="pick-price">{e(p['price_text'])}</span>
          </li>"""
            )
        cards.append(
            f"""      <article class="pick-card">
        <h3>{e(pick['title'])}</h3>
        <p class="pick-who">{e(pick['who'])}</p>
        <ul class="pick-list">
{chr(10).join(items_html)}
        </ul>
        <p class="pick-total"><span>예상 합계 (최저 시세 기준)</span><strong>{fmt_won_man(total)}</strong></p>
        <p class="pick-note">{e(pick['note'])}</p>
      </article>"""
        )
    return f"""<section class="section" id="picks" aria-labelledby="picks-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="picks-title">상황별 추천 조합</h2>
      <p>예산과 용도에 맞춰 바로 따라 살 수 있는 조합 예시입니다. 제품 이름을 누르면 아래 비교표의 해당 줄로 이동합니다.</p>
    </div>
    <div class="picks">
{chr(10).join(cards)}
    </div>
    <p class="note">합계는 각 제품의 2026년 12월 최저 시세를 단순 합산한 값으로, 실제 결제가·배송비·쿠폰에 따라 달라질 수 있습니다.</p>
  </div>
</section>"""


def render_category_section(c: dict) -> str:
    products = [p for p in PRODUCTS if p["cat"] == c["id"]]
    rows = []
    for p in products:
        url = coupang_search(p["query"])
        rows.append(
            f"""          <tr id="{p['id']}">
            <th class="col-product" scope="row">
              <div class="product-head">
                <span class="product-name">{e(p['name'])}</span>
                <span class="badge">{e(p['badge'])}</span>
                <span class="product-tag">{e(p['tagline'])}</span>
              </div>
            </th>
            <td class="spec-list">{e(p['specs'])}</td>
            <td><span class="price">{e(p['price_text'])}<small>2026.12 시세</small></span></td>
            <td class="fit">{e(p['fit'])}</td>
            <td>
              <a class="btn-coupang" data-coupang-slot="{p['id']}" href="{e(url)}" target="_blank" rel="noopener nofollow" aria-label="{e(p['name'])} 쿠팡에서 가격 확인하기">쿠팡에서 가격 확인하기 <span class="arrow" aria-hidden="true">↗</span></a>
            </td>
          </tr>"""
        )
    tips = "\n".join(f"      <li>{e(t)}</li>" for t in c["tips"])
    return f"""<section class="section" id="{c['id']}" aria-labelledby="{c['id']}-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="{c['id']}-title"><span class="num">{c['num']}</span>{e(c['heading'])}</h2>
      <p>{e(c['desc'])}</p>
    </div>
    <ul class="tips" aria-label="{e(c['name'])} 고르는 포인트">
{tips}
    </ul>
    <p class="table-hint">← 표를 좌우로 밀어 전체 내용을 볼 수 있어요</p>
    <div class="table-wrap">
      <table class="cmp">
        <caption>{e(c['heading'])} — 제품별 핵심 스펙·가격대·추천 대상 비교표</caption>
        <thead>
          <tr>
            <th class="col-product" scope="col">제품</th>
            <th class="col-spec" scope="col">핵심 스펙</th>
            <th class="col-price" scope="col">가격대</th>
            <th class="col-fit" scope="col">추천 대상</th>
            <th class="col-cta" scope="col">가격 확인</th>
          </tr>
        </thead>
        <tbody>
{chr(10).join(rows)}
        </tbody>
      </table>
    </div>
    <p class="note">가격은 {UPDATED_KO} 기준 다나와·쿠팡·컴퓨존 등 온라인 최저가 시세를 참고한 대략치이며, 색상·구성·행사에 따라 달라집니다. 구매 전 판매 페이지에서 최종 가격과 옵션을 확인하세요.</p>
  </div>
</section>"""


def render_ali_section() -> str:
    cards = []
    for p in ALI_PRODUCTS:
        cards.append(
            f"""      <article class="ali-card" id="{p['id']}">
        <p class="ali-top"><span class="badge ali-badge">{e(p['badge'])}</span><span class="ali-cat">{e(p['cat'])}</span></p>
        <h3>{e(p['name'])}</h3>
        <p class="ali-tag">{e(p['tagline'])}</p>
        <p class="ali-spec">{e(p['specs'])}</p>
        <p class="ali-price"><strong>{e(p['price_text'])}</strong><span>{e(p['usd_text'])}</span></p>
        <p class="ali-meta">{e(p['meta'])}</p>
        <p class="ali-fit">{e(p['fit'])}</p>
        <a class="btn-ali" data-ali-slot="{p['id']}" href="{e(p['affiliate_url'])}" target="_blank" rel="noopener noreferrer sponsored" aria-label="{e(p['name'])} 알리익스프레스에서 가격 확인하기">알리익스프레스에서 보기 <span class="arrow" aria-hidden="true">↗</span></a>
      </article>"""
        )
    return f"""<section class="section" id="ali" aria-labelledby="ali-title">
  <div class="wrap">
    <div class="ali-disclosure-box" role="note"><strong>알리익스프레스 제휴 고지</strong> · {e(ALI_DISCLOSURE)}</div>
    <div class="section-head">
      <h2 id="ali-title"><span class="num ali-num">07</span>알리익스프레스 직구 가성비 추천 {len(ALI_PRODUCTS)}종</h2>
      <p>국내 쿠팡과 가격 차이가 뚜렷하거나 국내에서 구하기 어려운 데스크 보조 아이템을 알리익스프레스에서 골랐습니다. {UPDATED_ALI_KO} 한국 배송(KRW) 기준 가격·평점이며, 옵션·쿠폰·신규 회원 혜택에 따라 달라집니다.</p>
    </div>
    <div class="ali-grid">
{chr(10).join(cards)}
    </div>
    <p class="note">가격·평점·판매량은 {UPDATED_ALI_KO} 알리익스프레스 한국 사이트(KRW) 표시 기준이며, 신규 회원 전용 혜택가와 쿠폰가가 포함된 값입니다. 달러 환산은 같은 날 원/달러 기준가({USD_KRW:,.1f}원)로 계산한 대략치이고, 실제 결제 가격은 옵션·배송지·환율·세일에 따라 달라집니다. 구매 전 상품 페이지에서 최종 가격과 옵션을 확인하세요.</p>
  </div>
</section>"""


def render_faq() -> str:
    blocks = []
    for q, answers in FAQS:
        body = "\n".join(f"          <p>{e(a)}</p>" for a in answers)
        blocks.append(
            f"""      <details>
        <summary>{e(q)}</summary>
        <div class="faq-a">
{body}
        </div>
      </details>"""
        )
    return f"""<section class="section" id="faq" aria-labelledby="faq-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="faq-title">자주 묻는 질문 (FAQ)</h2>
      <p>구매 전에 가장 많이 갈리는 다섯 가지를 짧게 정리했습니다.</p>
    </div>
    <div class="faq">
{chr(10).join(blocks)}
    </div>
  </div>
</section>"""


def render_footer() -> str:
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p class="footer-disclosure"><strong>쿠팡 파트너스 고지</strong> — 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
    <p class="footer-disclosure"><strong>알리익스프레스 제휴 고지</strong> — {e(ALI_DISCLOSURE)}</p>
    <p><strong>가격 안내</strong> — 가격은 {UPDATED_KO} 기준 온라인 최저가 시세를 참고한 대략치이며, 판매처·색상·구성·쿠폰에 따라 수시로 변동됩니다. 스펙은 제조사·판매처 공개 정보를 기준으로 정리했습니다.</p>
    <p><strong>확인 안내</strong> — 실제 제품의 구성과 상태는 각 판매 페이지의 상품 정보를 확인하세요.</p>
    <div class="footer-bottom">
      <span>© 2026 {e(SITE_NAME)} · 1987imzh-hash.github.io</span>
      <span><a href="#top">맨 위로 ↑</a></span>
    </div>
  </div>
</footer>"""


def build_index() -> str:
    sections = [
        render_hero(),
        render_categories(),
        render_picks(),
    ] + [render_category_section(c) for c in CATS] + [render_ali_section(), render_faq()]

    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(PAGE_TITLE)}</title>
  <meta name="description" content="{e(PAGE_DESC)}">
  <meta name="keywords" content="{e(PAGE_KEYWORDS)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="author" content="{e(SITE_NAME)}">
  <meta name="theme-color" content="#1d4ed8">
  <link rel="canonical" href="{SITE_URL}">
  <link rel="icon" href="{FAVICON}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{e(SITE_NAME)}">
  <meta property="og:title" content="{e(PAGE_TITLE)}">
  <meta property="og:description" content="{e(PAGE_DESC)}">
  <meta property="og:url" content="{SITE_URL}">
  <meta property="og:locale" content="ko_KR">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{e(PAGE_TITLE)}">
  <meta name="twitter:description" content="{e(PAGE_DESC)}">
  <link rel="stylesheet" href="styles.css">
  <script type="application/ld+json">
{json_ld()}
  </script>
</head>
<body>
<a class="skip-link" href="#main">본문으로 바로 가기</a>
{render_header()}
<main id="main">
{chr(10).join(sections)}
</main>
{render_footer()}
<script src="app.js" defer></script>
</body>
</html>
"""


def build_links() -> dict:
    # 기존 links.json에 들어 있는 쿠팡 파트너스 affiliate_url은 재빌드할 때 보존합니다.
    existing = {}
    existing_path = ROOT / "links.json"
    if existing_path.exists():
        try:
            existing = json.loads(existing_path.read_text(encoding="utf-8")).get("slots", {})
        except (ValueError, OSError):
            existing = {}

    slots = {}
    for p in PRODUCTS:
        old = existing.get(p["id"]) or {}
        slots[p["id"]] = {
            "name": p["name"],
            "category": CAT_BY_ID[p["cat"]]["name"],
            "search_url": coupang_search(p["query"]),
            "affiliate_url": old.get("affiliate_url", ""),
        }

    ali_slots = {}
    for p in ALI_PRODUCTS:
        ali_slots[p["id"]] = {
            "name": p["name"],
            "category": p["cat"],
            "product_url": p["product_url"],
            "affiliate_url": p["affiliate_url"],
            "price_text": p["price_text"],
            "rating": p["meta"],
        }

    return {
        "updated": UPDATED,
        "note": (
            "affiliate_url이 비어 있으면 search_url(쿠팡 검색)로 연결됩니다. "
            "쿠팡 파트너스 승인 후 각 제품의 affiliate_url에 발급받은 링크를 넣으면 "
            "페이지를 고치지 않아도 버튼이 자동으로 파트너스 링크로 바뀝니다."
        ),
        "slots": slots,
        "aliexpress": {
            "updated": UPDATED_ALI,
            "tracking_id": ALI_TRACKING_ID,
            "disclosure": ALI_DISCLOSURE,
            "note": (
                "알리익스프레스 제휴 포털(portals.aliexpress.com) Link Generator로 "
                "Tracking ID 'default', Ship to Korea로 발급한 추적 링크입니다. "
                "상품 원본 URL은 product_url, 페이지 버튼에 쓰이는 추적 링크는 affiliate_url입니다."
            ),
            "slots": ali_slots,
        },
    }


def build_sitemap() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE_URL}</loc>
    <lastmod>{UPDATED_ALI}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
</urlset>
"""


def main() -> None:
    (ROOT / "index.html").write_text(build_index(), encoding="utf-8")
    (ROOT / "links.json").write_text(
        json.dumps(build_links(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    print(f"built: index.html ({len(PRODUCTS)} products, {len(CATS)} categories, {len(PICKS)} picks)")
    print("built: links.json, sitemap.xml")


if __name__ == "__main__":
    main()
